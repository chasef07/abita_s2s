import asyncio
import json
import unittest
from dataclasses import replace
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, Mock, patch

import httpx
import test_office_startup as existing
from livekit.agents import room_io
from test_staff_tasks import CONFIG, NEED, receipt

from abita_s2s.budgets import DRAIN
from abita_s2s.config import load_config
from abita_s2s.runtime import session_startup as startup


class Room:
    def __init__(self):
        self.handlers = {}
        self.connected = True
        self.remote_participants = {"caller": SimpleNamespace(identity="caller")}

    def on(self, name, fn):
        self.handlers[name] = fn

    def off(self, name, fn):
        self.handlers.pop(name)

    def isconnected(self):
        return self.connected

    def disconnect(self):
        self.connected = False
        self.handlers["disconnected"]()


class LifecycleTests(unittest.IsolatedAsyncioTestCase):
    async def test_missing_sip_is_bounded_and_listener_removed(self):
        room = Room()
        ctx = SimpleNamespace(
            room=room, wait_for_participant=AsyncMock(side_effect=asyncio.Event().wait)
        )

        async def absent(**_):
            await asyncio.Event().wait()

        ctx.wait_for_participant = absent
        with (
            patch.object(startup, "SIP_WAIT_SECONDS", 0.01),
            self.assertRaises(TimeoutError),
        ):
            await startup.wait_for_sip(ctx)
        self.assertEqual(room.handlers, {})

    async def test_disconnect_cancels_sip_wait(self):
        room, entered, cancelled = Room(), asyncio.Event(), asyncio.Event()

        async def absent(**_):
            entered.set()
            try:
                await asyncio.Event().wait()
            finally:
                cancelled.set()

        task = asyncio.create_task(
            startup.wait_for_sip(
                SimpleNamespace(room=room, wait_for_participant=absent)
            )
        )
        await entered.wait()
        room.disconnect()
        with self.assertRaisesRegex(RuntimeError, "disconnected"):
            await task
        self.assertTrue(cancelled.is_set())
        self.assertEqual(room.handlers, {})

    async def test_disconnect_during_session_start_cancels_start(self):
        for participant_only in (False, True):
            room, entered, cancelled = Room(), asyncio.Event(), asyncio.Event()

            async def start(**_):
                entered.set()
                try:
                    await asyncio.Event().wait()
                finally:
                    cancelled.set()

            ctx = SimpleNamespace(room=room, is_fake_job=lambda: False)
            task = asyncio.create_task(
                startup.start_session(
                    SimpleNamespace(start=start),
                    ctx,
                    room_io.RoomOptions(participant_identity="caller"),
                    Mock(),
                )
            )
            await entered.wait()
            if participant_only:
                room.handlers["participant_disconnected"](
                    SimpleNamespace(identity="caller")
                )
            else:
                room.disconnect()
            with self.assertRaisesRegex(RuntimeError, "disconnected"):
                await task
            self.assertTrue(cancelled.is_set())
            self.assertEqual(room.handlers, {})

    async def test_caller_already_gone_before_session_start_is_rejected(self):
        room = Room()
        room.remote_participants.clear()
        ctx = SimpleNamespace(room=room, is_fake_job=lambda: False)
        session = SimpleNamespace(start=AsyncMock())
        with self.assertRaisesRegex(RuntimeError, "disconnected"):
            await startup.start_session(
                session, ctx, room_io.RoomOptions(participant_identity="caller"), Mock()
            )
        session.start.assert_not_awaited()

    async def test_session_start_failure_closes_application_transports(self):
        callbacks = []
        client = httpx.AsyncClient(
            transport=httpx.MockTransport(lambda _: httpx.Response(500))
        )
        ctx = SimpleNamespace(
            is_fake_job=lambda: True,
            room=Mock(),
            add_shutdown_callback=callbacks.append,
        )
        session = SimpleNamespace(
            start=AsyncMock(side_effect=RuntimeError("failed")), on=Mock()
        )
        generic = MagicMock()
        generic.__getitem__.return_value = Mock(return_value=session)
        with (
            patch.dict(
                "os.environ",
                {"ABITA_CONSOLE_OFFICE": "spring-hill"},
                clear=True,
            ),
            patch.object(startup, "AgentSession", generic),
            patch.object(startup, "create_model"),
            patch.object(startup.httpx, "AsyncClient", return_value=client),
            self.assertRaisesRegex(RuntimeError, "failed"),
        ):
            await startup.start_voice_call(ctx)
        self.assertTrue(client.is_closed)
        await asyncio.gather(*(callback() for callback in callbacks))

    async def test_sip_wait_timeout_shuts_down_cleanly(self):
        room = Room()
        shutdown = Mock()

        async def absent(**_):
            await asyncio.Event().wait()

        ctx = SimpleNamespace(
            is_fake_job=lambda: False,
            connect=AsyncMock(),
            room=room,
            wait_for_participant=absent,
            shutdown=shutdown,
        )
        with patch.object(startup, "SIP_WAIT_SECONDS", 0.01):
            await startup.start_voice_call(ctx)
        shutdown.assert_called_once_with(reason="caller_left_before_sip")
        self.assertEqual(room.handlers, {})

    async def test_caller_disconnect_before_session_start_shuts_down_cleanly(self):
        callbacks = []
        shutdown = Mock()
        client = httpx.AsyncClient(
            transport=httpx.MockTransport(lambda _: httpx.Response(500))
        )
        ctx = SimpleNamespace(
            is_fake_job=lambda: True,
            room=Mock(),
            add_shutdown_callback=callbacks.append,
            shutdown=shutdown,
        )
        session = SimpleNamespace(start=AsyncMock(), on=Mock())
        generic = MagicMock()
        generic.__getitem__.return_value = Mock(return_value=session)
        with (
            patch.dict(
                "os.environ",
                {"ABITA_CONSOLE_OFFICE": "spring-hill"},
                clear=True,
            ),
            patch.object(startup, "AgentSession", generic),
            patch.object(startup, "create_model"),
            patch.object(startup.httpx, "AsyncClient", return_value=client),
            patch.object(
                startup,
                "start_session",
                AsyncMock(
                    side_effect=startup.CallerLeftEarly(
                        "Caller disconnected before session startup"
                    )
                ),
            ),
        ):
            await startup.start_voice_call(ctx)
        self.assertTrue(client.is_closed)
        shutdown.assert_called_once_with(reason="caller_disconnected_before_startup")
        await asyncio.gather(*(callback() for callback in callbacks))

    async def test_concurrent_sdk_cleanup_cancels_read_and_drains_accepted_http_write(
        self,
    ):
        entered, finish, read_cancelled = (
            asyncio.Event(),
            asyncio.Event(),
            asyncio.Event(),
        )
        order = []

        async def response(request):
            entered.set()
            await finish.wait()
            self.assertTrue(read_cancelled.is_set())
            order.append("write")
            return httpx.Response(201, json=receipt(json.loads(request.content)))

        client = httpx.AsyncClient(transport=httpx.MockTransport(response))
        with patch.object(startup.httpx, "AsyncClient", return_value=client):
            ctx, args = await existing.StartupTests.run_startup(
                self, True, env={"ABITA_CONSOLE_OFFICE": "spring-hill"}
            )
        dependencies = args["dependencies"]
        owner, resolver = dependencies.staff_tasks, dependencies.resolver
        owner._product._config = replace(
            owner._product._config,
            staff_tasks_url=CONFIG.staff_tasks_url,
            product_secret=CONFIG.product_secret,
        )
        owner.state.call = replace(owner.state.call, caller_phone="+15555550101")

        async def private_read():
            try:
                await asyncio.Event().wait()
            finally:
                read_cancelled.set()

        resolver._precall = asyncio.create_task(private_read())
        owner.save(**NEED)
        self.assertFalse(entered.is_set())
        app_close = ctx.add_shutdown_callback.call_args.args[0]
        closing = asyncio.gather(app_close(), app_close())
        await asyncio.wait_for(entered.wait(), 1)
        await asyncio.wait_for(read_cancelled.wait(), 1)
        self.assertFalse(client.is_closed)
        self.assertEqual(owner.save(**NEED)["outcome"], "failed")
        finish.set()
        await closing
        self.assertEqual(order, ["write"])
        self.assertTrue(client.is_closed)

    async def test_cleanup_budget_expires_visibly_and_closes_transport(self):
        ctx, args = await existing.StartupTests.run_startup(
            self, True, env={"ABITA_CONSOLE_OFFICE": "spring-hill"}
        )
        owner = args["dependencies"].insurance
        pending = asyncio.create_task(asyncio.Event().wait())
        owner._writes._last_sent = pending
        try:
            with (
                patch.object(startup, "DRAIN", replace(DRAIN, seconds=0.01)),
                self.assertRaises(TimeoutError),
            ):
                await ctx.add_shutdown_callback.call_args.args[0]()
            self.assertTrue(owner._middleware._client.is_closed)
            self.assertTrue(owner.state.record.closed)
            self._cleanups.pop()
        finally:
            pending.cancel()
            await asyncio.gather(pending, return_exceptions=True)


class StagingConfigTests(unittest.TestCase):
    def test_staging_never_inherits_production_backend_keys(self):
        env = {
            "LIVEKIT_AGENT_DEPLOYMENT": "staging",
            "AMD_API_URL": "https://production.example",
            "AMD_API_TOKEN": "production",
        }
        with (
            patch.dict("os.environ", env, clear=True),
            self.assertRaisesRegex(ValueError, "staging"),
        ):
            load_config()

    def test_staging_requires_every_key_and_distinct_credentials(self):
        env = {
            "LIVEKIT_AGENT_DEPLOYMENT": "staging",
            "STAGING_AMD_API_URL": "https://sandbox.example",
            "STAGING_AMD_API_TOKEN": "sandbox",
            "STAGING_ACUITY_PRODUCT_KNOWLEDGE_URL": "https://sandbox.example/v1/agent/knowledge/search",
            "STAGING_ACUITY_PRODUCT_HANDOFF_URL": "https://sandbox.example/v1/handoffs",
            "STAGING_ABITA_EYE_GROUP_PRODUCT_SERVICE_SECRET": "sandbox-product",
        }
        with patch.dict("os.environ", env, clear=True):
            config = load_config()
            self.assertEqual(config.middleware_token, "sandbox")
            self.assertEqual(config.staff_tasks_url, "https://sandbox.example/v1/tasks")
        for key in env:
            if key.startswith("STAGING_"):
                missing = {k: v for k, v in env.items() if k != key}
                with (
                    patch.dict("os.environ", missing, clear=True),
                    self.assertRaises(ValueError),
                ):
                    load_config()
                with (
                    patch.dict(
                        "os.environ",
                        {**env, key.removeprefix("STAGING_"): env[key]},
                        clear=True,
                    ),
                    self.assertRaises(ValueError),
                ):
                    load_config()

    def test_unknown_deployment_fails(self):
        with (
            patch.dict(
                "os.environ",
                {"LIVEKIT_AGENT_DEPLOYMENT": "preview"},
                clear=True,
            ),
            self.assertRaises(ValueError),
        ):
            load_config()
