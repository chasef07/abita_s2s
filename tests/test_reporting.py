"""Offline Product lifecycle contracts and LiveKit's session-end boundary."""

import asyncio
import json
import unittest
from dataclasses import replace
from datetime import UTC, datetime, timedelta
from unittest.mock import AsyncMock, Mock, patch

import httpx
from livekit.agents import AgentSession, llm
from livekit.agents.voice.events import CloseEvent, CloseReason
from livekit.agents.voice.report import SessionReport
from owner_fixtures import registered as record_registration
from test_call_labels import choice
from test_patient_resolution import CONFIG, call_state, receipt

from abita_s2s.budgets import CLOSEOUT, FINISH, RETRY_PAUSE
from abita_s2s.config import load_config
from abita_s2s.identity import PatientResolver
from abita_s2s.integrations.patient_middleware import PatientMiddleware
from abita_s2s.observability.call_labels import INTENT_CRITERIA, OUTCOME_CRITERIA
from abita_s2s.observability.judges import JURORS
from abita_s2s.offices import get_office_profile
from abita_s2s.runtime.reporting import CallReporter, ReportingError
from abita_s2s.staff_tasks import Draft, StaffTasks

ACK = {"status": "created", "interactionId": "d3665980-68ce-4336-87af-e2ba40ad2e8e"}
REPORT = {
    "job_id": "job-test",
    "room": "room-test",
    "chat_history": {"items": []},
    "events": [{"type": "close", "reason": "participant_disconnected", "error": None}],
    "usage": [{"model": "gpt-live", "input_audio_tokens": 24}],
}
OUTCOME = {
    "action": "BOOKED",
    "externalPatientId": "original-patient",
    "newAppointmentId": "42",
    "bookingResult": {"status": "booked", "appointmentId": 42},
}


def minute_call():
    call = call_state().call
    return replace(call, session_started_at=datetime.now(UTC) - timedelta(minutes=1))


class ReportingTests(unittest.IsolatedAsyncioTestCase):
    def reporter(
        self,
        handler=None,
        drain=None,
        evaluate=None,
        call=None,
        openrouter_key=None,
    ):
        self.requests = []
        pause = patch(
            "abita_s2s.runtime.reporting.RETRY_PAUSE", replace(RETRY_PAUSE, seconds=0)
        )
        pause.start()
        self.addCleanup(pause.stop)
        if evaluate is not None:
            evaluator = patch(
                "abita_s2s.runtime.reporting.evaluate_call", side_effect=evaluate
            )
            evaluator.start()
            self.addCleanup(evaluator.stop)

        async def receive(request):
            self.requests.append(json.loads(request.content))
            self.assertEqual(request.headers["Authorization"], "Bearer offline-secret")
            if handler:
                return await handler(request)
            return httpx.Response(201, json=ACK)

        client = httpx.AsyncClient(transport=httpx.MockTransport(receive))
        self.addAsyncCleanup(client.aclose)
        return CallReporter(
            call or minute_call(),
            client,
            replace(
                CONFIG,
                interaction_url="https://product.test/v1/ai/interactions",
                product_secret="offline-secret",
                openrouter_key=openrouter_key,
            ),
            drain or AsyncMock(),
            "Hours\nWeekdays 9 to 5.",
            "### Medical visits\n\n- Aetna PPO `aetna-ppo`: accepted",
        )

    async def test_sweetwater_reports_dialed_number_and_product_location(self):
        office = get_office_profile("sweetwater")
        for inbound in office.trunk_numbers:
            with self.subTest(inbound=inbound):
                call = replace(call_state(office=office).call, called_number=inbound)
                reporter = self.reporter(call=call, evaluate=AsyncMock(return_value={}))
                reporter.started = True
                reporter.appointment(OUTCOME, "booked")
                await reporter.finish(lambda: REPORT)
                self.assertEqual(
                    [request["kind"] for request in self.requests],
                    ["START", "OUTCOME_CHECKPOINT", "CLOSEOUT"],
                )
                for request in self.requests:
                    self.assertEqual(
                        request["officeKey"],
                        "sweetwater-optical"
                        if inbound == "+17864657479"
                        else "sweetwater",
                    )
                    self.assertEqual(request["officePhone"], inbound)
        self.assertEqual(office.trunk_numbers[0], "+17864657475")

    async def test_native_report_and_ordered_private_outcomes_survive_cancellation(
        self,
    ):
        released = asyncio.Event()

        async def drain():
            await released.wait()
            reporter.record(
                "staff_task", {"outcome": "created", "taskId": "private-task"}
            )
            reporter.appointment(OUTCOME, "booked")

        reporter = self.reporter(drain=drain)
        reporter.started = True
        waiter = asyncio.create_task(reporter.finish(lambda: REPORT))
        await asyncio.sleep(0)
        waiter.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await waiter
        released.set()
        await reporter.finish()
        await reporter.finish()
        self.assertEqual(
            [p["kind"] for p in self.requests],
            ["START", "OUTCOME_CHECKPOINT", "CLOSEOUT"],
        )
        closeout = self.requests[-1]
        self.assertEqual(closeout["status"], "COMPLETED")
        self.assertEqual(closeout["transcript"], REPORT)
        self.assertEqual(
            closeout["appointmentOutcome"]["externalPatientId"], "original-patient"
        )
        self.assertEqual(
            closeout["closeoutPayload"]["domainOutcomes"][0]["evidence"]["taskId"],
            "private-task",
        )
        self.assertNotIn("closeoutPayload", self.requests[0])
        self.assertNotIn("transcript", self.requests[1])

    async def test_actual_sdk_report_serializes_without_a_custom_transcript(self):
        history = llm.ChatContext()
        history.add_message(role="user", content="Thank you")
        native = SessionReport(
            job_id="job",
            room_id="room-id",
            room="room",
            options=AgentSession().options,
            events=[CloseEvent(reason=CloseReason.PARTICIPANT_DISCONNECTED)],
            chat_history=history,
        )
        reporter = self.reporter()
        reporter.started = True
        await reporter.finish(native.to_dict)
        self.assertEqual(self.requests[-1]["transcript"], native.to_dict())
        self.assertEqual(self.requests[-1]["status"], "COMPLETED")

    async def test_payload_is_snapshotted_before_async_delivery(self):
        reporter = self.reporter()
        outcome = {**OUTCOME, "bookingResult": {"status": "booked"}}
        reporter.appointment(outcome, "booked")
        outcome["bookingResult"]["status"] = "changed"
        await reporter.finish()
        self.assertEqual(
            self.requests[1]["appointmentOutcome"]["bookingResult"]["status"], "booked"
        )

    async def test_evaluation_runs_after_drain_and_is_in_the_same_closeout(self):
        events = []
        evidence = {
            "status": "complete",
            "evaluatorVersion": "typesafe-trace-v1",
            "results": {
                "outcome": {
                    "answers": {
                        "claims_supported": {"type": "boolean", "probability": 0.37}
                    }
                }
            },
        }

        async def drain():
            events.append("drain")

        async def evaluate(report, api_key, _, **__):
            self.assertEqual(report, REPORT)
            events.append("evaluate")
            return evidence

        reporter = self.reporter(drain=drain, evaluate=evaluate)
        reporter.started = True
        await reporter.finish(lambda: REPORT)
        await reporter.finish(lambda: REPORT)
        self.assertEqual(events, ["drain", "evaluate"])
        self.assertEqual([p["kind"] for p in self.requests], ["START", "CLOSEOUT"])
        self.assertEqual(self.requests[-1]["closeoutPayload"]["evaluation"], evidence)

    async def test_partial_judge_results_reach_product_closeout(self):
        history = llm.ChatContext()
        history.items.append(llm.AgentConfigUpdate(instructions="Manage appointments."))
        history.add_message(role="user", content="Please help with an appointment.")
        report = {**REPORT, "chat_history": history.to_dict()}
        reporter = self.reporter(openrouter_key="offline")
        reporter.started = True

        def respond(request):
            payload = json.loads(request.content)
            if payload["model"] == JURORS[-1]:
                return httpx.Response(400, json={"error": "private body"})
            answers = {
                name: (
                    {
                        "type": "score",
                        "score": 1.5,
                        "probabilities": {"1": 0.5, "2": 0.5},
                    }
                    if question["type"] == "score"
                    else {"type": "noul", "noul": 0.5}
                )
                for name, question in payload["questions"].items()
                if name != "emergency_policy_followed"
            }
            return httpx.Response(200, json={"answers": answers})

        client = httpx.AsyncClient(transport=httpx.MockTransport(respond))
        with (
            patch(
                "abita_s2s.observability.evaluation.httpx.AsyncClient",
                return_value=client,
            ),
            self.assertLogs("abita_s2s.observability.evaluation", "ERROR"),
        ):
            await reporter.finish(lambda: report)
        closeout = self.requests[-1]
        self.assertEqual(closeout["status"], "COMPLETED")
        evaluation = closeout["closeoutPayload"]["evaluation"]
        self.assertEqual(evaluation["status"], "incomplete")
        self.assertEqual(
            set(evaluation["results"]),
            {
                "knowledge_available",
                "office_question_answered",
                "appointment_datetime_correct",
                "call_ended_correctly",
                "transfer_policy_followed",
                "insurance_listed",
                "expressed_sentiment",
            },
        )
        self.assertEqual(
            evaluation["results"]["office_question_answered"],
            {
                "verdict": True,
                "probability": 0.5,
                "votes": dict.fromkeys(JURORS[:-1], 0.5),
                "errors": {JURORS[-1]: "HTTPStatusError"},
            },
        )
        self.assertEqual(
            evaluation["results"]["expressed_sentiment"],
            {
                "score": 1.5,
                "votes": dict.fromkeys(JURORS[:-1], 1.5),
                "errors": {JURORS[-1]: "HTTPStatusError"},
            },
        )
        self.assertEqual(
            evaluation["errors"]["emergency_policy_followed"]["errors"],
            {**dict.fromkeys(JURORS[:-1], "ValueError"), JURORS[-1]: "HTTPStatusError"},
        )
        self.assertNotIn("private body", json.dumps(closeout))

    async def test_recorded_appointment_write_opens_the_date_check(self):
        for evidence, asked in (
            (OUTCOME, True),
            ({**OUTCOME, "bookingResult": {"status": "rejected"}}, False),
            (None, False),
        ):
            history = llm.ChatContext()
            history.add_message(role="user", content="Book Wednesday at ten.")
            history.items.extend(
                [
                    llm.FunctionCall(
                        call_id="book-1", name="book_appointment", arguments="{}"
                    ),
                    llm.FunctionCallOutput(
                        call_id="book-1",
                        name="book_appointment",
                        output="Your visit is set for Wednesday at ten.",
                        is_error=False,
                    ),
                ]
            )
            report = {**REPORT, "chat_history": history.to_dict()}
            reporter = self.reporter(openrouter_key="offline")
            reporter.started = True
            if evidence:
                reporter.appointment(evidence, evidence["bookingResult"]["status"])
            asked_questions = []

            def respond(request):
                payload = json.loads(request.content)
                asked_questions.extend(payload["questions"])
                return httpx.Response(200, json={"answers": {}})

            client = httpx.AsyncClient(transport=httpx.MockTransport(respond))
            with (
                self.subTest(evidence=evidence),
                patch(
                    "abita_s2s.observability.evaluation.httpx.AsyncClient",
                    return_value=client,
                ),
                self.assertLogs("abita_s2s.observability.evaluation", "ERROR"),
            ):
                await reporter.finish(lambda: report)
            self.assertEqual("appointment_datetime_correct" in asked_questions, asked)
            evaluation = self.requests[-1]["closeoutPayload"]["evaluation"]
            if not asked:
                self.assertEqual(
                    evaluation["results"]["appointment_datetime_correct"]["status"],
                    "unknown",
                )

    async def test_classification_receives_drained_receipts_and_reaches_closeout(self):
        history = llm.ChatContext()
        history.add_message(role="user", content="Please save this for staff.")
        history.add_message(role="user", content="Yes, that works. Thank you.")
        report = {**REPORT, "chat_history": history.to_dict()}

        async def drain():
            reporter.record("staff_task", {"outcome": "created", "taskId": "synthetic"})

        reporter = self.reporter(openrouter_key="offline", drain=drain)
        reporter.started = True
        requests = []

        def respond(request):
            payload = json.loads(request.content)
            if "intent" in payload["questions"]:
                requests.append(payload)
                answers = {
                    "intent": choice(INTENT_CRITERIA, "records_or_forms"),
                    "outcome": choice(OUTCOME_CRITERIA, "resolved"),
                }
            else:
                answers = {
                    name: (
                        {"type": "score", "score": 2, "probabilities": {"2": 1}}
                        if question["type"] == "score"
                        else {"type": "noul", "noul": 0.8}
                    )
                    for name, question in payload["questions"].items()
                }
            return httpx.Response(200, json={"answers": answers})

        client = httpx.AsyncClient(transport=httpx.MockTransport(respond))
        with patch(
            "abita_s2s.observability.evaluation.httpx.AsyncClient", return_value=client
        ):
            await reporter.finish(lambda: report)
        self.assertEqual(sorted(p["model"] for p in requests), sorted(JURORS))
        closeout = self.requests[-1]["closeoutPayload"]
        self.assertEqual(
            requests[0]["state"]["closeout"]["domainOutcomes"],
            closeout["domainOutcomes"],
        )
        self.assertEqual(closeout["domainOutcomes"][0]["outcome"], "staff_task_created")
        self.assertEqual(closeout["evaluation"]["classification"]["status"], "complete")
        self.assertEqual(
            closeout["evaluation"]["classification"]["outcome"], "resolved"
        )

    async def finish_with_non_finite_answer(self, sender):
        history = llm.ChatContext()
        history.add_message(role="user", content="Please save this for staff.")
        report = {**REPORT, "chat_history": history.to_dict()}
        reporter = self.reporter(openrouter_key="offline")
        reporter.started = True

        def respond(request):
            payload = json.loads(request.content)
            if "intent" in payload["questions"]:
                answers = {
                    "intent": choice(INTENT_CRITERIA, "records_or_forms"),
                    "outcome": choice(OUTCOME_CRITERIA, "resolved"),
                }
                poisoned = sender == "labeler" and "intent"
            else:
                answers = {
                    name: (
                        {"type": "score", "score": 2, "probabilities": {"2": 1}}
                        if question["type"] == "score"
                        else {"type": "noul", "noul": 0.8}
                    )
                    for name, question in payload["questions"].items()
                }
                poisoned = sender == payload["model"] and "office_question_answered"
            if poisoned:
                answers[poisoned] = {"type": "noul", "noul": float("nan")}
            return httpx.Response(
                200, content=json.dumps({"answers": answers}).encode()
            )

        client = httpx.AsyncClient(transport=httpx.MockTransport(respond))
        with patch(
            "abita_s2s.observability.evaluation.httpx.AsyncClient", return_value=client
        ):
            await reporter.finish(lambda: report)
        closeout = self.requests[-1]
        self.assertEqual(closeout["kind"], "CLOSEOUT")
        json.dumps(closeout, allow_nan=False)
        return closeout["closeoutPayload"]["evaluation"]

    async def test_non_finite_labeler_answer_invalidates_classification_not_closeout(
        self,
    ):
        evaluation = await self.finish_with_non_finite_answer("labeler")
        invalid = dict.fromkeys(JURORS, "ValueError")
        self.assertEqual(
            evaluation["classification"],
            {
                "version": "call-labels-v2",
                "model": "jury",
                "jurors": list(JURORS),
                "servedModels": {},
                "answers": {},
                "status": "incomplete",
                "errors": {"intent": invalid, "outcome": invalid},
                "reason": "intent_no_quorum;outcome_no_quorum",
            },
        )

    async def test_non_finite_juror_answer_invalidates_that_juror_not_closeout(self):
        with self.assertLogs("abita_s2s.observability.evaluation", "ERROR"):
            evaluation = await self.finish_with_non_finite_answer(JURORS[1])
        for name in ("office_question_answered", "expressed_sentiment"):
            self.assertEqual(
                evaluation["results"][name]["errors"], {JURORS[1]: "ValueError"}
            )

    async def test_missing_report_closeout_has_skipped_classification(self):
        reporter = self.reporter()
        await reporter.finish()
        self.assertEqual(
            self.requests[-1]["closeoutPayload"]["evaluation"]["classification"],
            {
                "version": "call-labels-v2",
                "model": "jury",
                "status": "skipped",
                "reason": "native_report_unavailable",
            },
        )

    async def test_evaluation_timeout_or_error_still_delivers_completed_call(self):
        history = llm.ChatContext()
        history.items.append(llm.AgentConfigUpdate(instructions="Manage appointments."))
        history.add_message(role="user", content="Please cancel my visit.")
        report = {**REPORT, "chat_history": history.to_dict()}

        async def hang(*_, **__):
            await asyncio.Event().wait()

        for failure, reason in [
            (hang, "TimeoutError"),
            (ValueError("private"), "ValueError"),
        ]:
            reporter = self.reporter(openrouter_key="offline")
            reporter.started = True
            with (
                patch(
                    "abita_s2s.observability.evaluation.evaluate_judges",
                    side_effect=failure,
                ),
                patch("abita_s2s.observability.evaluation.EVALUATION_SECONDS", 0.01),
                patch("abita_s2s.observability.evaluation.EVALUATION_GRACE_SECONDS", 0),
                self.assertLogs("abita_s2s.observability.evaluation", "ERROR"),
            ):
                await reporter.finish(lambda: report)
            self.assertEqual(self.requests[-1]["status"], "COMPLETED")
            evaluation = self.requests[-1]["closeoutPayload"]["evaluation"]
            self.assertEqual(evaluation["status"], "incomplete")
            self.assertEqual(evaluation["reason"], reason)

    async def test_hung_checkpoint_cannot_hold_back_closeout(self):
        async def handler(request):
            if json.loads(request.content)["kind"] != "CLOSEOUT":
                await asyncio.Event().wait()
            return httpx.Response(201, json=ACK)

        budgets = []

        async def evaluate(*_, budget, **__):
            budgets.append(budget)
            return {}

        reporter = self.reporter(handler=handler, evaluate=evaluate)
        reporter.started = True
        reporter.appointment(OUTCOME, "booked")
        with (
            patch("abita_s2s.runtime.reporting.FINISH", replace(FINISH, seconds=0.5)),
            patch(
                "abita_s2s.runtime.reporting.CLOSEOUT", replace(CLOSEOUT, seconds=0.3)
            ),
            self.assertLogs("abita_s2s.runtime.reporting", "ERROR"),
        ):
            await asyncio.wait_for(reporter.finish(lambda: REPORT), 1)
        self.assertEqual(self.requests[-1]["kind"], "CLOSEOUT")
        self.assertEqual(self.requests[-1]["appointmentOutcome"]["action"], "BOOKED")
        self.assertLess(budgets[0], 0.2)

    async def test_closeout_evaluates_with_configured_key_and_call_knowledge(self):
        calls = []

        async def evaluate(report, api_key, _, *, office_knowledge, **__):
            calls.append((api_key, office_knowledge))
            return {}

        reporter = self.reporter(evaluate=evaluate, openrouter_key="config-key")
        reporter.started = True
        await reporter.finish(lambda: REPORT)
        self.assertEqual(calls, [("config-key", "Hours\nWeekdays 9 to 5.")])

    async def test_staff_delivery_exception_or_cancellation_fails_closeout(self):
        for error in (RuntimeError("delivery failed"), asyncio.CancelledError()):
            with self.subTest(error=type(error).__name__):
                owner = StaffTasks(call_state(), Mock(), Mock())
                owner._drafts["accepted"] = Draft(Mock(), None)
                owner._deliver = AsyncMock(side_effect=error)
                reporter = self.reporter(drain=owner.aclose)
                reporter.started = True
                await reporter.finish(lambda: REPORT)
                self.assertEqual(self.requests[-1]["status"], "FAILED")
                self.assertTrue(
                    self.requests[-1]["closeoutPayload"]["mutationDrainFailed"]
                )

    async def test_final_staff_receipt_is_in_closeout_including_failed_delivery(self):
        from test_staff_tasks import NEED, StaffTaskTests
        from test_staff_tasks import receipt as task_receipt

        for status in (201, 403):

            async def receive(request, payload):
                return httpx.Response(status, json=task_receipt(payload))

            async with StaffTaskTests().setup_session(receive) as (
                _,
                _,
                state,
                owner,
                requests,
                _,
            ):
                reporter = self.reporter(drain=owner.aclose)
                reporter.started = True
                state.reporter = reporter
                owner.save(**NEED, call_id="draft-save")
                self.assertEqual(requests, [])
                await reporter.finish(lambda: REPORT)
                closeout = self.requests[-1]
                self.assertEqual(
                    closeout["status"], "COMPLETED" if status == 201 else "FAILED"
                )
                facts = closeout["closeoutPayload"]["domainOutcomes"]
                self.assertEqual(len(facts), 1)
                self.assertEqual(facts[0]["callId"], "draft-save")
                self.assertEqual(
                    facts[0]["outcome"],
                    "staff_task_created" if status == 201 else "staff_task_failed",
                )
                self.assertEqual(len(requests), 1)

    async def test_verified_and_switched_patients_reach_product_classification(self):
        reporter = self.reporter()
        state = call_state(None)
        state.reporter = reporter
        responses = [
            receipt(),
            receipt("chart-john", "John", "03/04/1981"),
        ]
        async with httpx.AsyncClient(
            transport=httpx.MockTransport(
                lambda request: httpx.Response(200, json=responses.pop(0))
            )
        ) as client:
            resolver = PatientResolver(state, PatientMiddleware(client, CONFIG))
            self.addAsyncCleanup(resolver.aclose)
            await resolver.resolve("Jane", "01/02/1980")
            await resolver.resolve("John", "03/04/1981")
        await reporter.finish(lambda: REPORT)
        facts = self.requests[-1]["closeoutPayload"]["domainOutcomes"]
        self.assertEqual(
            [f["outcome"] for f in facts], ["patient_verified", "patient_switched"]
        )
        self.assertTrue(all(f["status"] == "success" for f in facts))
        self.assertEqual(facts[-1]["evidence"]["externalPatientId"], "chart-john")

    async def test_resolving_late_created_chart_preserves_new_patient_classification(
        self,
    ):
        for registered, status in (("created", "success"), ("partial", "partial")):
            with self.subTest(registered=registered):
                reporter = self.reporter()
                state = call_state(None)
                state.reporter = reporter
                record_registration(state, "chart-jane", registered)
                reporter.record(
                    "patient",
                    {
                        "outcome": registered,
                        "externalPatientId": "chart-jane",
                        "superseded": True,
                    },
                )
                responses = [receipt()]
                async with httpx.AsyncClient(
                    transport=httpx.MockTransport(
                        lambda request: httpx.Response(200, json=responses.pop(0))
                    )
                ) as client:
                    resolver = PatientResolver(state, PatientMiddleware(client, CONFIG))
                    self.addAsyncCleanup(resolver.aclose)
                    await resolver.resolve(
                        "Jane", "01/02/1980", call_id="identity-call"
                    )
                await reporter.finish(lambda: REPORT)
                facts = self.requests[-1]["closeoutPayload"]["domainOutcomes"]
                current = [f for f in facts if not f["evidence"].get("superseded")]
                self.assertEqual(current[-1]["outcome"], f"patient_{registered}")
                self.assertEqual(current[-1]["status"], status)
                self.assertEqual(current[-1]["callId"], "identity-call")

    async def test_transient_delivery_retries_identical_envelope(self):
        async def handler(request):
            if len(self.requests) == 1:
                raise httpx.ReadTimeout("secret URL", request=request)
            return httpx.Response(200, json=ACK)

        reporter = self.reporter(handler)
        await reporter.finish()
        self.assertEqual(self.requests[0], self.requests[1])
        self.assertEqual(len(self.requests), 3)

    async def test_invalid_acknowledgement_is_not_success(self):
        async def handler(request):
            return httpx.Response(200, json={"status": "created", "interactionId": 123})

        reporter = self.reporter(handler)
        with (
            self.assertLogs("abita_s2s.runtime.reporting", "ERROR"),
            self.assertRaises(ReportingError),
        ):
            await reporter.finish()
        self.assertEqual(len(self.requests), 4)


class ReportingConfigTests(unittest.TestCase):
    def test_reporting_requires_valid_endpoint_and_credential(self):
        for url in (
            "http://product.test/v1/ai/interactions",
            "https://user:password@product.test/v1/ai/interactions",
            "https://product.test/other",
            "https://product.test/v1/ai/interactions?q=1",
        ):
            with (
                patch.dict(
                    "os.environ",
                    {
                        "ACUITY_PRODUCT_INTERACTION_URL": url,
                    },
                    clear=True,
                ),
                self.assertRaises(ValueError),
            ):
                load_config()
        with (
            patch.dict(
                "os.environ",
                {
                    "ACUITY_PRODUCT_INTERACTION_URL": "https://product.test/v1/ai/interactions",
                },
                clear=True,
            ),
            self.assertRaisesRegex(ValueError, "SECRET"),
        ):
            load_config()

    def test_staging_does_not_ingest_interactions_while_production_does(self):
        with patch.dict(
            "os.environ",
            {
                "ACUITY_PRODUCT_INTERACTION_URL": "https://production.test/v1/ai/interactions",
                "ABITA_EYE_GROUP_PRODUCT_SERVICE_SECRET": "prod-secret",
                "LIVEKIT_AGENT_DEPLOYMENT": "production",
            },
            clear=True,
        ):
            config = load_config()
            self.assertFalse(config.staging)
            self.assertEqual(
                config.interaction_url,
                "https://production.test/v1/ai/interactions",
            )
        with patch.dict(
            "os.environ",
            {
                "ACUITY_PRODUCT_INTERACTION_URL": "https://production.test/v1/ai/interactions",
                "LIVEKIT_AGENT_DEPLOYMENT": "staging",
                "STAGING_ACUITY_PRODUCT_KNOWLEDGE_URL": "https://sandbox.test/v1/agent/knowledge/search",
                "STAGING_ACUITY_PRODUCT_HANDOFF_URL": "https://sandbox.test/v1/handoffs",
                "STAGING_ABITA_EYE_GROUP_PRODUCT_SERVICE_SECRET": "sandbox-secret",
                "STAGING_AMD_API_URL": "https://sandbox.test",
                "STAGING_AMD_API_TOKEN": "sandbox-token",
            },
            clear=True,
        ):
            config = load_config()
            self.assertTrue(config.staging)
            self.assertIsNone(config.interaction_url)
