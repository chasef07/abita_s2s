"""Behavioral identity tests using the real HTTP contract with offline records."""

import asyncio
import json
import unittest
from datetime import UTC, datetime
from types import SimpleNamespace
from unittest.mock import Mock

import httpx
from insurance_fixtures import decision, listed, office_plans
from livekit.agents.llm.tool_context import ToolContext
from livekit.agents.llm.utils import build_strict_openai_schema
from owner_fixtures import call_owners, leave, revoke, select

from abita_s2s.agent import AbitaAgent
from abita_s2s.config import Config
from abita_s2s.identity import (
    PatientResolver,
)
from abita_s2s.insurance_list import OfficePlans
from abita_s2s.integrations.patient_middleware import PatientMiddleware
from abita_s2s.name_matcher import phone_name_matches
from abita_s2s.offices import SPRING_HILL
from abita_s2s.records import Candidate
from abita_s2s.scheduling.appointments import Scheduling
from abita_s2s.staff_tasks import _same_patient
from abita_s2s.state import CallContext, CallState
from abita_s2s.tools.patients import PatientTools

DOB = "01/02/1980"
SAME_PATIENT = (
    ("Jon said after John verified the chart", "Doe, John", "Jon", None, False, True),
    ("Jon repeated after Jon verified John", "Doe, John", "Jon", "Jon", True, True),
    ("Janet said after Jane", "Doe, Jane", "Janet", None, True, True),
    (
        "Anna Jones after Ann Smith, same DOB; open product call on last names",
        "Smith, Ann",
        "Anna",
        None,
        False,
        True,
    ),
    (
        "Ann Jones after Ann Smith, same DOB; open product call on last names",
        "Smith, Ann",
        "Ann",
        None,
        True,
        True,
    ),
)

CONFIG = Config(middleware_url="https://middleware.test", middleware_token="test-auth")


def call_state(phone="+15555550101", office=SPRING_HILL):
    state = CallState(
        CallContext("call", datetime.now(UTC), office, caller_phone=phone)
    )
    state.plans = office_plans()
    return state


def candidate(patient_id="chart-jane", name="Jane", dob="01/02/1980"):
    return {
        "status": "candidate",
        "patientId": patient_id,
        "firstName": name,
        "lastName": "Doe",
        "dob": dob,
    }


def receipt(patient_id="chart-jane", name="Jane", dob="01/02/1980", **extra):
    return {
        "status": "verified",
        "patientId": patient_id,
        "name": f"Doe, {name}",
        "dob": dob,
        "phone": "+15555550999",
        "insuranceCarrier": "Test Insurance",
        "insuranceDecision": decision(),
        "insPlanId": "private-plan",
        "respPartyId": "private-party",
        "routing": "optical_only",
        "preauthRequired": True,
        "appointmentsStatus": "none",
        "appointments": [],
        **extra,
    }


def search(*matches, complete=True):
    if not complete:
        return {"status": "unresolved", "reason": "incomplete_identity"}
    if not matches:
        return {"status": "not_found"}
    if len(matches) > 1:
        return {"status": "multiple_matches", "matches": list(matches)}
    m = matches[0]
    return receipt(m["patientId"], m["firstName"], m["dob"])


class PatientResolutionTests(unittest.IsolatedAsyncioTestCase):
    def resolver(self, responses, state=None):
        requests = []

        async def handler(request):
            requests.append(json.loads(request.content))
            body = responses.pop(0)
            if callable(body):
                return await body(request)
            return httpx.Response(200, json=body)

        client = httpx.AsyncClient(transport=httpx.MockTransport(handler))
        self.addAsyncCleanup(client.aclose)
        resolver = PatientResolver(
            state or call_state(), PatientMiddleware(client, CONFIG)
        )
        self.addAsyncCleanup(resolver.aclose)
        return resolver, requests

    async def preload(self, resolver):
        resolver.start_phone_lookup()
        await resolver._precall
        self.assertIsNone(resolver.state.chart())

    async def test_resolution_shows_the_chart_plan_staff_note(self):
        for note, shown in (
            ("Humana Gold Plus HMO", 'Staff note, private: "Humana Gold Plus HMO".'),
            (None, None),
        ):
            with self.subTest(note=note):
                r, _ = self.resolver(
                    [receipt(insuranceCarrier="ICARE", insuranceNote=note)]
                )
                answer = (await r.resolve("Jane", "01/02/1980"))["answer"]
                self.assertIn("Insurance on file: ICARE.", answer)
                if shown:
                    self.assertIn(shown, answer)
                else:
                    self.assertNotIn("Staff note", answer)

    async def test_resolution_tells_a_bad_debt_patient_to_call_billing(self):
        for bad_debt in (True, False):
            with self.subTest(bad_debt=bad_debt):
                r, _ = self.resolver([receipt(badDebt=bad_debt)])
                answer = (await r.resolve("Jane", "01/02/1980"))["answer"]
                self.assertEqual("(786) 446-8333" in answer, bad_debt)

    async def test_resolution_says_when_the_patient_has_no_completed_visit(self):
        for fields, shown in (
            ({"hasCompletedVisit": False}, True),
            ({"hasCompletedVisit": True}, False),
            ({}, False),
        ):
            with self.subTest(fields=fields):
                r, _ = self.resolver([receipt(**fields)])
                answer = (await r.resolve("Jane", "01/02/1980"))["answer"]
                self.assertEqual("no completed visit here" in answer, shown)

    def icare_state(self):
        state = call_state()
        state.plans = OfficePlans.model_validate(
            {
                "medical": [
                    listed("Humana Medicaid HMO", carrierId="car303033"),
                    listed("Aetna Medicare HMO", carrierId="car40907"),
                    listed("Simply Medicaid", carrierId="car40907"),
                ],
                "routine_vision": [
                    listed(
                        "Simply Medicaid Vision", "routine_vision", carrierId="car40907"
                    )
                ],
            }
        )
        return state

    async def answer(self, state, **fields):
        leave(state)
        r, _ = self.resolver([receipt(**fields)], state=state)
        return (await r.resolve("Jane", "01/02/1980"))["answer"]

    async def test_resolution_lists_several_carrier_plans_beside_the_note(self):
        for note, instruction in (
            (
                "Simply Medicaid Vision:Icare",
                "For a new visit, confirm the one the staff note names; if it names"
                " none of them, ask which plan is on the card.",
            ),
            (None, "For a new visit, ask which plan is on the card."),
        ):
            with self.subTest(note=note):
                answer = await self.answer(
                    self.icare_state(),
                    insuranceCarrier="ICARE HEALTH OPTIONS TPA",
                    insuranceCarrierId="car40907",
                    insuranceNote=note,
                )
                self.assertIn(
                    "This carrier pays for several plans for medical visits: Aetna"
                    " Medicare HMO `aetna-medicare-hmo`; Simply Medicaid"
                    f" `simply-medicaid`. {instruction}",
                    answer,
                )
                self.assertNotIn("Humana Medicaid HMO", answer)
                if note:
                    self.assertIn(f'Staff note, private: "{note}".', answer)

    async def test_resolution_names_a_carrier_plan_when_it_is_the_only_one(self):
        state = self.icare_state()
        for carrier, shown, hidden in (
            (
                "car303033",
                "The carrier's only plan for medical visits: Humana Medicaid HMO "
                "`humana-medicaid-hmo`. No plan in the Insurance list uses this"
                " carrier for routine vision exams; for a new visit, ask which plan is"
                " on the card.",
                "several plans",
            ),
            (
                "car40907",
                "The carrier's only plan for routine vision exams: Simply Medicaid"
                " Vision `simply-medicaid-vision`.",
                "only plan for medical",
            ),
            (
                "car999",
                "No plan in the Insurance list uses this carrier",
                "carrier's only plan",
            ),
        ):
            with self.subTest(carrier=carrier):
                answer = await self.answer(state, insuranceCarrierId=carrier)
                self.assertIn(shown, answer)
                self.assertNotIn(hidden, answer)

    async def test_resolution_keeps_the_note_beside_an_only_plan(self):
        answer = await self.answer(
            self.icare_state(),
            insuranceCarrierId="car303033",
            insuranceNote="Humana Medicaid HMO",
        )
        self.assertIn('Staff note, private: "Humana Medicaid HMO".', answer)
        self.assertNotIn("confirm the one the staff note names", answer)

    async def test_resolution_asks_per_visit_type_when_both_have_several_plans(self):
        state = call_state()
        state.plans = OfficePlans.model_validate(
            {
                coverage: [
                    listed(label, coverage, carrierId="car40907")
                    for label in ("Aetna", "Simply Medicaid")
                ]
                for coverage in ("medical", "routine_vision")
            }
        )
        answer = await self.answer(
            state, insuranceCarrierId="car40907", insuranceNote="Simply Medicaid"
        )
        self.assertEqual(answer.count("confirm the one the staff note names"), 2)

    async def test_resolution_omits_carrier_plans_without_a_list_or_carrier(self):
        for plans, carrier in ((None, "car1"), (office_plans(), None)):
            with self.subTest(carrier=carrier):
                state = call_state()
                state.plans = plans
                r, _ = self.resolver([receipt(insuranceCarrierId=carrier)], state=state)
                answer = (await r.resolve("Jane", "01/02/1980"))["answer"]
                self.assertNotIn("this carrier", answer)

    async def test_active_patient_wins_over_matching_phone_record(self):
        r, calls = self.resolver([receipt("chart-existing")])
        await self.preload(r)
        select(r.state, receipt("chart-created"))

        result = await r.resolve("Jane", "01/02/1980")

        self.assertEqual(result["outcome"], "verified")
        self.assertEqual(r.state.chart().patientId, "chart-created")
        self.assertEqual(len(calls), 1)

    async def test_phone_fast_path_preserves_private_receipt_and_caller_separation(
        self,
    ):
        r, calls = self.resolver([receipt()])
        await self.preload(r)
        result = await r.resolve("Jane", DOB)
        self.assertEqual(result["outcome"], "verified")
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0]["phone"], r.state.call.caller_phone)
        self.assertNotIn("insPlanId", r.state.chart().model_dump())
        self.assertNotIn("respPartyId", r.state.chart().model_dump())
        for private in (
            "chart-jane",
            "private-plan",
            "private-party",
            "01/02/1980",
            "+1555555",
        ):
            self.assertNotIn(private, json.dumps(result))
        self.assertEqual((await r.resolve("Jane", None))["outcome"], "verified")
        self.assertEqual(len(calls), 1)

    async def test_phone_match_and_first_name_alone_never_verify(self):
        r, calls = self.resolver([receipt(badDebt=True, insuranceCarrier="Aetna")])
        await self.preload(r)
        scheduling = Scheduling(r.state, r, Mock())
        tools = PatientTools(r, Mock(), scheduling)
        context = SimpleNamespace(
            userdata=r.state, function_call=SimpleNamespace(call_id="tool-call")
        )

        asked = await tools.resolve_patient(context, "Jane", None)

        self.assertEqual(asked, "needs_input: What is the patient's date of birth?")
        self.assertIsNone(r.state.chart())
        self.assertIsNone(r.state.identity.claim.dob)
        self.assertEqual(len(calls), 1)

        verified = await tools.resolve_patient(context, "Jane", DOB)

        self.assertIn("I found the patient record", verified)
        self.assertIn("Aetna", verified)
        self.assertEqual(r.state.chart().patientId, "chart-jane")
        self.assertEqual(len(calls), 1)

    async def test_phone_chart_serves_one_activation_and_later_returns_read_fresh(self):
        r, calls = self.resolver(
            [
                receipt(insuranceCarrier="At call start"),
                receipt("chart-john", "John", "03/04/1990"),
                receipt(insuranceCarrier="Read fresh"),
            ]
        )
        await self.preload(r)
        self.assertEqual(
            r._candidates,
            (Candidate.model_validate(candidate()),),
        )
        self.assertEqual((await r.resolve("Jane", DOB))["outcome"], "verified")
        self.assertEqual(r.state.chart().insuranceCarrier, "At call start")
        self.assertEqual(len(calls), 1)
        self.assertEqual((await r.resolve("John", "03/04/1990"))["outcome"], "switched")

        back = await r.resolve("Jane", DOB)

        self.assertEqual(back["outcome"], "switched")
        self.assertEqual(r.state.chart().insuranceCarrier, "Read fresh")
        self.assertEqual(calls[-1]["patientId"], "chart-jane")
        self.assertEqual(len(calls), 3)

    async def test_phone_chart_is_dropped_when_another_patient_activates_first(self):
        r, calls = self.resolver(
            [
                receipt(insuranceCarrier="At call start"),
                receipt("chart-john", "John", "03/04/1990"),
                receipt(insuranceCarrier="Read fresh"),
            ]
        )
        await self.preload(r)
        self.assertEqual((await r.resolve("John", "03/04/1990"))["outcome"], "verified")

        self.assertEqual((await r.resolve("Jane", DOB))["outcome"], "switched")

        self.assertEqual(r.state.chart().insuranceCarrier, "Read fresh")
        self.assertEqual(calls[-1]["patientId"], "chart-jane")

    async def test_ambiguous_repeat_keeps_the_patient_and_omits_chart_text(self):
        responses = [
            {
                "status": "multiple_matches",
                "matches": [candidate(), candidate("chart-jane-2", dob="05/06/2010")],
            },
            receipt(
                appointmentsStatus="found",
                appointments=[
                    {
                        "id": 77,
                        "date": "2026-09-20",
                        "time": "10:00 AM",
                        "provider": "Dr. Bach",
                    }
                ],
            ),
        ]
        r, _ = self.resolver(responses)
        await self.preload(r)
        scheduling = Scheduling(r.state, r, Mock())
        tools = PatientTools(r, Mock(), scheduling)
        context = SimpleNamespace(
            userdata=r.state, function_call=SimpleNamespace(call_id="tool-call")
        )

        loaded = await tools.resolve_patient(context, "Jane", "01/02/1980")
        self.assertIn("Existing appointments:", loaded)
        active = r.state.chart()

        repeated = await tools.resolve_patient(context, "Jane", None)

        self.assertEqual(repeated, "needs_input: What is the patient's date of birth?")
        self.assertIs(r.state.chart(), active)

    async def test_a_reload_after_a_phone_chart_reads_fresh_tokens(self):
        def chart(token):
            return receipt(
                appointmentsStatus="found",
                appointments=[
                    {
                        "id": 77,
                        "date": "2026-09-20",
                        "time": "10:00 AM",
                        "provider": "Dr. Bach",
                        "cancellationToken": f"{token}-cancel",
                        "rescheduleToken": f"{token}-reschedule",
                    }
                ],
            )

        r, requests = self.resolver(
            [chart("call-start"), chart("reloaded"), chart("again")]
        )
        await self.preload(r)
        await r.resolve("Jane", DOB)
        self.assertEqual(len(requests), 1)
        revoke(r.state)

        await r.resolve("Jane", None)

        self.assertEqual(
            requests[-1], {"patientId": "chart-jane", "office": "spring-hill"}
        )
        tokens = r.state.chart().appointments[0]
        self.assertEqual(
            (tokens.cancellationToken, tokens.rescheduleToken),
            ("reloaded-cancel", "reloaded-reschedule"),
        )
        self.assertTrue(await r.reload_chart())
        self.assertEqual(
            r.state.chart().appointments[0].rescheduleToken, "again-reschedule"
        )
        leave(r.state)
        self.assertFalse(await r.reload_chart())
        self.assertEqual(len(requests), 3)

    async def test_reload_is_discarded_when_the_patient_changes_during_it(self):
        started, release = asyncio.Event(), asyncio.Event()

        async def slow(request):
            started.set()
            await release.wait()
            return httpx.Response(200, json=receipt())

        r, _ = self.resolver(
            [receipt(), slow, receipt("chart-john", "John", "03/04/1990")],
            call_state(None),
        )
        await r.resolve("Jane", "01/02/1980")
        reloading = asyncio.create_task(r.reload_chart())
        await started.wait()
        self.assertEqual((await r.resolve("John", "03/04/1990"))["outcome"], "switched")
        release.set()
        self.assertFalse(await reloading)
        self.assertEqual(r.state.chart().patientId, "chart-john")

    async def test_reload_never_activates_a_different_chart(self):
        for chart in (receipt("chart-john"), receipt(dob="05/06/2010")):
            with self.subTest(chart=chart["patientId"], dob=chart["dob"]):
                r, _ = self.resolver([receipt(), chart], call_state(None))
                await r.resolve("Jane", "01/02/1980")
                active = r.state.chart()
                self.assertFalse(await r.reload_chart())
                self.assertIs(r.state.chart(), active)

    async def test_no_caller_id_requires_dob_then_hydrates(self):
        r, calls = self.resolver([receipt()], call_state(None))
        r.start_phone_lookup()
        self.assertIsNone(r._precall)
        self.assertEqual(
            (await r.resolve(None, None))["answer"],
            "needs_input: What is the patient's first name?",
        )
        self.assertEqual(
            (await r.resolve("Jane", None))["answer"],
            "needs_input: What is the patient's date of birth?",
        )
        self.assertEqual(calls, [])
        self.assertEqual((await r.resolve(None, "01/02/1980"))["outcome"], "verified")
        self.assertEqual(
            calls[0],
            {"firstName": "Jane", "dob": "01/02/1980", "office": "spring-hill"},
        )
        self.assertEqual(len(calls), 1)

    async def test_same_name_requires_dob_and_same_dob_remains_ambiguous(self):
        for second_dob in ("02/03/1982", "01/02/1980"):
            r, calls = self.resolver(
                [
                    {
                        "status": "multiple_matches",
                        "matches": [candidate(), candidate("other", dob=second_dob)],
                    },
                    receipt(),
                ]
            )
            await self.preload(r)
            self.assertEqual(
                (await r.resolve("Jane", None))["answer"],
                "needs_input: What is the patient's date of birth?",
            )
            self.assertIsNone(r.state.chart())
            result = await r.resolve(None, "01/02/1980")
            self.assertEqual(
                result["outcome"],
                "multiple_matches" if second_dob == "01/02/1980" else "verified",
            )
            self.assertEqual(len(calls), 1 if second_dob == "01/02/1980" else 2)

    async def test_same_name_switch_with_supplied_conflicting_dob(self):
        r, _ = self.resolver(
            [
                {
                    "status": "multiple_matches",
                    "matches": [candidate(), candidate("other", dob="02/03/1982")],
                },
                receipt(),
                receipt("other", dob="02/03/1982"),
            ]
        )
        await self.preload(r)
        await r.resolve("Jane", "01/02/1980")
        self.assertEqual((await r.resolve("Jane", None))["outcome"], "multiple_matches")
        self.assertEqual((await r.resolve("Jane", "02/03/1982"))["outcome"], "switched")
        self.assertEqual(r.state.chart().patientId, "other")

    async def test_changed_name_clears_active_immediately_and_does_not_inherit_dob(
        self,
    ):
        r, calls = self.resolver([receipt(), receipt("john", "John")])
        await self.preload(r)
        await r.resolve("Jane", "01/02/1980")
        self.assertEqual(
            (await r.resolve("John", None))["answer"],
            "needs_input: What is the patient's date of birth?",
        )
        self.assertIsNone(r.state.chart())
        self.assertEqual(len(calls), 1)
        self.assertEqual((await r.resolve(None, "01/02/1980"))["outcome"], "switched")

    async def test_conflicting_dob_never_activates_phone_candidate_and_correction_can_retry(
        self,
    ):
        r, _ = self.resolver([receipt(), search(), receipt()])
        await self.preload(r)
        self.assertEqual(
            (await r.resolve("Jane", "02/03/1982"))["outcome"], "not_found"
        )
        self.assertIsNone(r.state.chart())
        self.assertEqual((await r.resolve(None, "01/02/1980"))["outcome"], "verified")

    async def test_no_match_routes_to_new_patient_intake_not_staff(self):
        r, _ = self.resolver([search()])
        answer = (await r.resolve("Jane", "01/02/1980"))["answer"]
        self.assertIn("New patient intake", answer)
        self.assertNotIn("staff", answer)

    async def test_complete_absence_is_distinct_from_failed_partial_or_unexpected_search(
        self,
    ):
        for body, outcome in [
            (search(), "not_found"),
            (search(complete=False), "lookup_failed"),
            (search(candidate(), complete=False), "lookup_failed"),
            ({"status": "error"}, "lookup_failed"),
            (
                {
                    "status": "candidates",
                    "source": "first_name",
                    "complete": True,
                    "matches": [candidate()],
                },
                "lookup_failed",
            ),
        ]:
            with self.subTest(body=body):
                r, _ = self.resolver([body, body])
                result = await r.resolve("Jane", "01/02/1980")
                self.assertEqual(result["outcome"], outcome)
                expected = "no_results: " if outcome == "not_found" else "blocked: "
                self.assertTrue(result["answer"].startswith(expected), result["answer"])
                self.assertIsNone(r.state.chart())

    async def test_complete_search_multiple_charts_never_hydrates(self):
        r, calls = self.resolver([search(candidate(), candidate("other"))])
        self.assertEqual(
            (await r.resolve("Jane", "01/02/1980"))["outcome"], "multiple_matches"
        )
        self.assertEqual(len(calls), 1)
        self.assertIsNone(r.state.chart())

    async def test_invalid_hydrated_receipts_never_activate(self):
        for override in (
            {"name": "Doe, John"},
            {"dob": "02/03/1982"},
            {"patientId": ""},
            {"name": None},
            {"dob": None},
            {"appointments": [{}]},
            {"appointmentsStatus": "unknown"},
        ):
            with self.subTest(override=override):
                r, _ = self.resolver(
                    [{**receipt(), **override}, {**receipt(), **override}]
                )
                self.assertEqual(
                    (await r.resolve("Jane", "01/02/1980"))["outcome"], "lookup_failed"
                )
                self.assertIsNone(r.state.chart())

    async def test_invalid_dob_is_rejected_before_read(self):
        for dob in ("02/30/1980", "13/01/1980", "01/01/2999", "1980-01-01", ""):
            r, calls = self.resolver([])
            self.assertEqual(
                (await r.resolve("Jane", dob))["answer"],
                "needs_input: Ask for a corrected date of birth in MM/DD/YYYY.",
            )
            self.assertEqual(calls, [])

    async def test_repeating_fuzzy_phone_name_keeps_patient_and_insurance(self):
        r, calls = self.resolver([receipt("chart-john", "John")])
        await self.preload(r)
        self.assertEqual((await r.resolve("Jon", DOB))["outcome"], "verified")
        active, since = r.state.chart(), r.state.identity.since

        result = await r.resolve("Jon", None)

        self.assertEqual(result["outcome"], "verified")
        self.assertIs(r.state.chart(), active)
        self.assertEqual(r.state.identity.since, since)
        self.assertEqual(len(calls), 1)

    async def test_same_patient_table_holds_each_site_rule(self):
        for label, chart, said, verified_by, resolver_same, staff_same in SAME_PATIENT:
            with self.subTest(label):
                r, _ = self.resolver(
                    [{**receipt("chart", chart.split(", ")[1]), "name": chart}]
                )
                if verified_by:
                    await self.preload(r)
                await r.resolve(verified_by or chart.split(", ")[1], DOB)
                self.assertIsNotNone(r.state.chart())
                self.assertIs(not r.begin_registration(said, DOB), resolver_same)
                self.assertIs(
                    _same_patient(
                        {"name": said, "dob": DOB},
                        {"id": "chart", "name": chart, "dob": DOB},
                    ),
                    staff_same,
                )

    async def test_appointment_load_error_is_retained_and_reloaded(self):
        r, calls = self.resolver([receipt(appointmentsStatus="error"), receipt()])
        self.assertEqual((await r.resolve("Jane", "01/02/1980"))["outcome"], "verified")
        self.assertEqual(r.state.chart().appointmentsStatus, "error")
        await r.resolve("Jane", None)
        self.assertEqual(r.state.chart().appointmentsStatus, "none")
        self.assertEqual(len(calls), 2)

    async def test_superseded_read_cannot_commit_even_if_transport_ignores_cancellation(
        self,
    ):
        started, release = asyncio.Event(), asyncio.Event()

        async def delayed(request):
            started.set()
            try:
                await release.wait()
            except asyncio.CancelledError:
                await release.wait()
            return httpx.Response(200, json=receipt())

        r, _ = self.resolver(
            [
                delayed,
                receipt("john", "John"),
            ]
        )
        first = asyncio.create_task(r.resolve("Jane", "01/02/1980"))
        await started.wait()
        self.assertEqual((await r.resolve("John", "01/02/1980"))["outcome"], "verified")
        release.set()
        self.assertEqual((await first)["outcome"], "superseded")
        self.assertEqual(r.state.chart().patientId, "john")

    async def test_cancelled_duplicate_waiter_leaves_shared_lookup_running(self):
        for cancelled_index in (0, 1):
            with self.subTest(cancelled_index=cancelled_index):
                started, release = asyncio.Event(), asyncio.Event()

                async def delayed(request):
                    started.set()
                    await release.wait()
                    return httpx.Response(200, json=search(candidate()))

                r, calls = self.resolver([delayed])
                first = asyncio.create_task(r.resolve("Jane", "01/02/1980"))
                await started.wait()
                second = asyncio.create_task(r.resolve("Jane", "01/02/1980"))
                await asyncio.sleep(0)
                tasks = (first, second)
                tasks[cancelled_index].cancel()
                with self.assertRaises(asyncio.CancelledError):
                    await tasks[cancelled_index]
                release.set()
                result = await tasks[1 - cancelled_index]
                self.assertEqual(result["outcome"], "verified")
                self.assertEqual(r.state.chart().patientId, "chart-jane")
                self.assertEqual(len(calls), 1)

    async def test_shutdown_fences_read_even_if_transport_swallows_cancellation(
        self,
    ):
        started, cancelled, release = asyncio.Event(), asyncio.Event(), asyncio.Event()

        async def delayed(request):
            started.set()
            while not release.is_set():
                try:
                    await release.wait()
                except asyncio.CancelledError:
                    cancelled.set()
            return httpx.Response(200, json=receipt())

        r, _ = self.resolver(
            [
                delayed,
            ]
        )
        task = asyncio.create_task(r.resolve("Jane", "01/02/1980"))
        await started.wait()
        closing = asyncio.create_task(r.aclose())
        await cancelled.wait()
        self.assertIsNone(r._token)
        release.set()
        await closing
        self.assertEqual((await task)["outcome"], "superseded")
        self.assertIsNone(r.state.chart())

    async def test_phone_absence_and_failure_leave_no_candidates(self):
        for body in [
            {"status": "not_found"},
            {"status": "error"},
            search(candidate(), complete=False),
            {"status": "multiple_matches", "matches": [candidate(), candidate()]},
            {**receipt(), "name": None},
        ]:
            r, _ = self.resolver([body, body])
            await self.preload(r)
            self.assertEqual(r._candidates, ())
            self.assertEqual(
                (await r.resolve("Jane", None))["answer"],
                "needs_input: What is the patient's date of birth?",
            )

    async def test_correction_while_phone_lookup_is_pending_uses_latest_identity(self):
        started, release = asyncio.Event(), asyncio.Event()

        async def delayed(request):
            started.set()
            await release.wait()
            return httpx.Response(
                200,
                json={
                    "status": "multiple_matches",
                    "matches": [candidate(), candidate("john", "John")],
                },
            )

        r, calls = self.resolver([delayed, receipt("john", "John")])
        r.start_phone_lookup()
        await started.wait()
        first = asyncio.create_task(r.resolve("Jane", None))
        await asyncio.sleep(0)
        latest = asyncio.create_task(r.resolve("John", DOB))
        await asyncio.sleep(0)
        release.set()
        self.assertEqual((await first)["outcome"], "superseded")
        self.assertEqual((await latest)["outcome"], "verified")
        self.assertEqual(r.state.chart().patientId, "john")
        self.assertEqual(len(calls), 2)
        self.assertEqual(calls[1]["patientId"], "john")

    async def test_shutdown_fences_pending_phone_lookup(self):
        started, cancelled, release = asyncio.Event(), asyncio.Event(), asyncio.Event()

        async def delayed(request):
            started.set()
            try:
                await release.wait()
            except asyncio.CancelledError:
                cancelled.set()
                await release.wait()
            return httpx.Response(200, json=receipt())

        r, _ = self.resolver([delayed])
        r.start_phone_lookup()
        await started.wait()
        resolving = asyncio.create_task(r.resolve("Jane", None))
        await asyncio.sleep(0)
        closing = asyncio.create_task(r.aclose())
        await cancelled.wait()
        release.set()
        await closing
        self.assertEqual((await resolving)["outcome"], "superseded")
        self.assertIsNone(r.state.chart())
        self.assertEqual(r._candidates, ())

    async def test_tool_schema_takes_only_a_name_and_dob(self):
        r, calls = self.resolver([])
        agent = AbitaAgent(call_owners(SPRING_HILL, resolver=r))
        resolve_patient = ToolContext(agent.tools).function_tools["resolve_patient"]
        schema = build_strict_openai_schema(resolve_patient)["function"]
        self.assertEqual(set(schema["parameters"]["properties"]), {"firstName", "dob"})
        self.assertFalse(schema["parameters"]["additionalProperties"])
        for value in schema["parameters"]["properties"].values():
            self.assertEqual(value["type"], ["string", "null"])
        self.assertEqual(calls, [])

    def test_phone_fuzzy_thresholds_match_agent_examples(self):
        for left, right in [
            ("Amy", "Emmy"),
            ("Jonatham", "Jonathan"),
            ("J-A-N-E", "Jane"),
        ]:
            self.assertTrue(phone_name_matches(left, right))
        for left, right in [
            ("Amy", "Emma"),
            ("Ann", "Joanne"),
            ("Alex", "Alexander"),
            ("Jame", "Jane"),
        ]:
            self.assertFalse(phone_name_matches(left, right))
