"""Trip when a LiveKit release drops or renames a private member the runtime relies on."""

import ast
import importlib
import inspect
import pkgutil
import textwrap
import unittest
from unittest.mock import patch

from livekit.agents.inference.realtime import DuplexModel, DuplexSession

import abita_s2s.runtime

UPSTREAM = inspect.getsourcefile(DuplexSession.__mro__[1])
MODULES = [
    importlib.import_module(f"abita_s2s.runtime.{module.name}")
    for module in pkgutil.iter_modules(abita_s2s.runtime.__path__)
] + [importlib.import_module("abita_s2s.model_config")]


def private(name: str) -> bool:
    return name.startswith("_") and not name.startswith("__")


def upstream_reads(cls: type) -> set[str]:
    """Private names the class loads off an object but never assigns or defines itself."""
    loaded: set[str] = set()
    owned = set(vars(cls))
    for node in ast.walk(ast.parse(textwrap.dedent(inspect.getsource(cls)))):
        if (
            isinstance(node, ast.Attribute)
            and isinstance(node.value, ast.Name)
            and private(node.attr)
        ):
            (owned if isinstance(node.ctx, ast.Store) else loaded).add(node.attr)
    return loaded - owned


async def idle(session):
    async for _ in session._msg_ch:
        pass


class LiveKitSurfaceTests(unittest.IsolatedAsyncioTestCase):
    async def test_livekit_reports_each_backend_response_for_tracing(self):
        """LiveKit traces the thinker only through this private event; we no longer do."""
        with patch.object(DuplexSession, "_main_task", idle):
            model = DuplexModel(
                "openai/gpt-live-1.1", api_key="offline", api_secret="offline"
            )
            live = DuplexSession(model)
        self.addAsyncCleanup(model.aclose)
        self.addAsyncCleanup(live.aclose)
        reports = []
        live.on("_delegated_response", reports.append)
        for inner in (
            {"type": "response.created", "response": {"id": "r1"}},
            {
                "type": "response.output_item.done",
                "item": {
                    "type": "message",
                    "status": "completed",
                    "content": [{"type": "output_text", "text": "Which city?"}],
                },
            },
            {"type": "response.completed", "response": {"id": "r1"}},
        ):
            live._handle_event(
                {"type": "response.event", "delegation_id": "d1", "event": inner}
            )
        (report,) = reports
        self.assertEqual(
            (report.delegation_id, report.response_id, report.text, report.error),
            ("d1", "r1", "Which city?", None),
        )

    async def test_each_private_member_read_exists_on_a_live_session(self):
        with patch.object(DuplexSession, "_main_task", idle):
            model = DuplexModel(
                "openai/gpt-live-1.1", api_key="offline", api_secret="offline"
            )
            live = DuplexSession(model)
        self.addAsyncCleanup(model.aclose)
        self.addAsyncCleanup(live.aclose)
        readers = [
            cls
            for module in MODULES
            for cls in vars(module).values()
            if inspect.isclass(cls) and cls.__module__ == module.__name__
        ]
        for reader in readers:
            for name in sorted(upstream_reads(reader)):
                with self.subTest(reader=reader.__name__, name=name):
                    self.assertTrue(
                        hasattr(live, name),
                        f"DuplexSession.{name}, read by {reader.__module__}."
                        f"{reader.__name__}, is gone from {UPSTREAM}; re-diff it",
                    )


if __name__ == "__main__":
    unittest.main()
