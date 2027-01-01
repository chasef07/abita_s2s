"""Model-facing appointment tools and availability presentation."""

from typing import Literal

from livekit.agents import RunContext, function_tool

from abita_s2s.insurance_contract import CoverageType
from abita_s2s.offices import SchedulingOfficeChoice
from abita_s2s.scheduling.appointments import Scheduling
from abita_s2s.state import CallState


class SchedulingTools:
    def __init__(self, scheduling: Scheduling) -> None:
        self._scheduling = scheduling

    @function_tool
    async def list_available_appointments(
        self,
        context: RunContext[CallState],
        visitType: CoverageType,
        insurancePlanId: str | None,
        startDate: str | None = None,
        office: SchedulingOfficeChoice | None = None,
        rescheduleAppointmentRef: str | None = None,
    ) -> str:
        """Find the active patient's first two-week Eastern-time window with openings, up to six weeks out.

        Requires a resolved or registered patient and no unfinished insurance write.
        With a plan, only doctors who take it are searched.

        Args:
            insurancePlanId: The caller-confirmed plan's ID from the Insurance list for visitType;
                null only for a move whose insurance has not changed since booking.
            rescheduleAppointmentRef: The loaded appointment being moved; every search for
                a move sends it; omit it for a new visit.
            startDate: YYYY-MM-DD, tomorrow or later; null defaults to tomorrow.
                For dates past the results, use the day after the searched-through date.
            office: Required caller-selected office for Hollywood/Sweetwater calls;
                omit for other offices and to keep a moved appointment at its office.
                Hollywood routine_vision callers may also choose north-miami-beach-optical;
                the result says what to ask first.
        """
        return await self._scheduling.availability_text(
            visitType, insurancePlanId, startDate, office, rescheduleAppointmentRef
        )

    @function_tool
    async def book_appointment(
        self,
        context: RunContext[CallState],
        appointmentSlotRef: str,
        appointmentReason: str,
        referringDoctor: str | None,
        readBack: Literal[True] | None,
        referringDoctorPhone: str | None = None,
        referringDoctorAddress: str | None = None,
    ) -> str:
        """Book a new appointment from a returned slot; use reschedule_appointment to move one.

        Args:
            appointmentSlotRef: The slot reference copied from the result line whose time you read back.
            appointmentReason: The visit reason the caller already gave, in their words. Never diagnose.
            readBack: True only after the caller says yes to a separate read-back; otherwise null.
                Choosing an offered time does not count.
            referringDoctor: The referring doctor's name, or null if the caller gave none.
            referringDoctorPhone: The referring doctor's phone, or null if unknown.
            referringDoctorAddress: The referring doctor's office address, or null if unknown.
        """
        return await self._scheduling.book(
            slot_ref=appointmentSlotRef,
            reason=appointmentReason,
            referrer=referringDoctor,
            referrer_phone=referringDoctorPhone,
            referrer_address=referringDoctorAddress,
            confirmed=readBack,
            call_id=context.function_call.call_id,
        )

    @function_tool
    async def cancel_appointment(
        self,
        context: RunContext[CallState],
        appointmentRef: str,
        readBack: Literal[True] | None,
    ) -> str:
        """Cancel the exact loaded appointment of a verified patient.

        Args:
            appointmentRef: The loaded appointment to cancel.
            readBack: True only after the caller confirms the exact date, time, provider
                and intent to cancel; otherwise null.
        """
        return await self._scheduling.cancel(
            confirmed=readBack,
            old_ref=appointmentRef,
            call_id=context.function_call.call_id,
        )

    @function_tool
    async def reschedule_appointment(
        self,
        context: RunContext[CallState],
        oldAppointmentRef: str,
        appointmentSlotRef: str,
        readBack: Literal[True] | None,
        appointmentReason: str | None = None,
    ) -> str:
        """Move a loaded appointment to a confirmed slot from a search that sent its reference.

        Books first, then cancels the old visit; report a partial success.

        Args:
            oldAppointmentRef: The loaded appointment being moved, as its search sent it.
            appointmentSlotRef: As book_appointment describes.
            readBack: True only after the caller confirms the old appointment and the new
                date, time and provider; otherwise null.
            appointmentReason: Only a new reason the caller volunteered; never ask for one.
        """
        return await self._scheduling.reschedule(
            old_ref=oldAppointmentRef,
            slot_ref=appointmentSlotRef,
            reason=appointmentReason,
            confirmed=readBack,
            call_id=context.function_call.call_id,
        )
