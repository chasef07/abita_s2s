import unittest
from types import SimpleNamespace
from unittest.mock import call, patch

from livekit.agents import AgentSession, UserStateChangedEvent
from livekit.agents.inference.realtime import DuplexModel, DuplexSession

from abita_s2s.runtime.silence import (
    CHECK_IN,
    COULD_NOT_FINISH,
    STILL_WORKING,
    BackendResponses,
    check_in_on_silence,
)


async def idle(session):
    async for _ in session._msg_ch:
        pass


def backend_event(kind, delegation_id="d1"):
    return {
        "type": "response.event",
        "delegation_id": delegation_id,
        "event": {"type": kind},
    }


class SilenceCheckInTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.backend = BackendResponses()
        self.session = AgentSession(
            llm=DuplexModel(
                "openai/gpt-live-1.1", api_key="offline", api_secret="offline"
            )
        )
        self.control = SimpleNamespace(leaving=False)
        check_in_on_silence(self.session, self.backend, self.control)
        self.reset = patch.object(self.session, "reset_away_timer").start()
        self.reply = patch.object(self.session, "generate_reply").start()
        self.addCleanup(patch.stopall)

    def user(self, new):
        self.session.emit(
            "user_state_changed",
            UserStateChangedEvent(old_state="listening", new_state=new),
        )

    def test_checks_in_when_caller_goes_away(self):
        self.user("speaking")
        self.reply.assert_not_called()
        self.user("away")
        self.reply.assert_called_once_with(instructions=CHECK_IN)

    def test_running_backend_response_tells_caller_it_is_still_working(self):
        self.backend.record(backend_event("response.created"))
        self.user("away")
        self.reply.assert_called_once_with(instructions=STILL_WORKING)
        self.reset.assert_called_once_with()

    def test_still_working_stops_after_three_lines_until_the_caller_speaks(self):
        self.backend.record(backend_event("response.created"))
        for _ in range(4):
            self.user("away")
        self.assertEqual(
            self.reply.call_args_list,
            [call(instructions=STILL_WORKING)] * 3 + [call(instructions=CHECK_IN)],
        )
        self.assertEqual(self.reset.call_count, 3)
        self.reply.reset_mock()
        self.user("speaking")
        self.user("away")
        self.reply.assert_called_once_with(instructions=STILL_WORKING)

    def test_failed_backend_response_tells_caller(self):
        for kind in ("response.failed", "response.incomplete"):
            with self.subTest(kind=kind):
                self.reply.reset_mock()
                self.backend.record(backend_event("response.created"))
                self.backend.record(backend_event(kind))
                self.reply.assert_called_once_with(instructions=COULD_NOT_FINISH)

    def test_completed_or_cancelled_backend_response_stays_quiet(self):
        for kind in ("response.completed", "response.cancelled"):
            self.backend.record(backend_event("response.created"))
            self.backend.record(backend_event(kind))
        self.reply.assert_not_called()

    def test_away_stays_quiet_for_a_leaving_call(self):
        self.control.leaving = True
        self.user("away")
        self.backend.record(backend_event("response.created"))
        self.user("away")
        self.reply.assert_not_called()
        self.reset.assert_not_called()

    def test_failure_stays_quiet_for_app_started_or_other_work_or_a_leaving_call(self):
        self.backend.record(backend_event("response.created", None))
        self.backend.record(backend_event("response.failed", None))
        self.backend.record(backend_event("response.created", "d1"))
        self.backend.record(backend_event("response.created", "d2"))
        self.backend.record(backend_event("response.failed", "d1"))
        self.control.leaving = True
        self.backend.record(backend_event("response.failed", "d2"))
        self.reply.assert_not_called()


class BackendResponsesTests(unittest.TestCase):
    def test_tracks_each_delegation_until_it_finishes(self):
        backend = BackendResponses()
        backend.record(backend_event("response.created", "d1"))
        backend.record(backend_event("response.created", "d2"))
        backend.record(backend_event("response.completed", "d1"))
        self.assertEqual(backend.running, {"d2"})
        backend.record(backend_event("response.failed", "d2"))
        self.assertEqual(backend.running, set())

    def test_caller_turn_counts_until_the_next_request_not_a_continuation(self):
        backend = BackendResponses()
        backend.delegation_created()
        backend.record(backend_event("response.created", "d1"))
        self.assertFalse(backend.caller_spoke_since_request)
        backend.caller_turn()
        backend.record(backend_event("response.completed", "d1"))
        backend.record(backend_event("response.created", "d1"))
        self.assertTrue(backend.caller_spoke_since_request)
        backend.delegation_created()
        self.assertTrue(backend.caller_spoke_since_request)
        backend.record(backend_event("response.completed", "d1"))
        backend.delegation_created()
        self.assertFalse(backend.caller_spoke_since_request)
        backend.caller_turn()
        backend.request_started()
        self.assertFalse(backend.caller_spoke_since_request)

    def test_new_connection_drops_responses_from_the_old_one(self):
        backend = BackendResponses()
        backend.record(backend_event("response.created"))
        backend.record({"type": "session.started"})
        self.assertEqual(backend.running, set())


class BackendCallerTurnTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        with patch.object(DuplexSession, "_main_task", idle):
            model = DuplexModel(
                "openai/gpt-live-1.1", api_key="offline", api_secret="offline"
            )
            self.live = DuplexSession(model)
        self.addAsyncCleanup(model.aclose)
        self.addAsyncCleanup(self.live.aclose)
        self.backend = BackendResponses()
        self.backend.follow(self.live)

    def receive(self, event):
        self.live.emit("openai_server_event_received", event)
        self.live._handle_event(event)

    def test_livekit_delegation_starts_a_new_request(self):
        self.backend.caller_turn()
        self.receive({"type": "session.delegation.created", "delegation": {"id": "d1"}})
        self.assertFalse(self.backend.caller_spoke_since_request)

    def test_caller_speech_counts_as_a_turn(self):
        self.backend.request_started()
        self.receive({"type": "session.input_transcript.delta", "delta": " Hi"})
        self.assertTrue(self.backend.caller_spoke_since_request)


if __name__ == "__main__":
    unittest.main()
