"""
History Service
RedhuS AI v2.0

Phase 3.9
Ticket Lifecycle & History Intelligence

Responsibilities:
- Create ticket history events
- Record lifecycle actions
- Record AI analysis
- Retrieve ticket history

IMPORTANT:
This service uses the current TicketHistory contract:

    event_type
    old_value
    new_value
    description
    changed_by

Do NOT use the old:
    action
    performed_by

contract.
"""

from models.ticket_models import TicketHistory

from constants import HistoryAction


class HistoryService:

    def __init__(
        self,
        history_repository
    ):
        self.history_repository = (
            history_repository
        )

    # =====================================================
    # GENERIC EVENT
    # =====================================================

    def add_event(
        self,
        ticket_id: str,
        event_type: str,
        old_value=None,
        new_value=None,
        description=None,
        changed_by=None
    ):
        """
        Create and persist a single history event.
        """

        history = TicketHistory(

            ticket_id=ticket_id,

            event_type=event_type,

            old_value=old_value,

            new_value=new_value,

            description=description,

            changed_by=changed_by

        )

        self.history_repository.add_history(
            history
        )

        return history

    # =====================================================
    # CREATED
    # =====================================================

    def record_created(
        self,
        ticket_id: str,
        changed_by=None
    ):
        """
        Record ticket creation.
        """

        return self.add_event(

            ticket_id=ticket_id,

            event_type=HistoryAction.CREATED,

            description="Ticket created",

            changed_by=changed_by

        )

    # =====================================================
    # UPDATED
    # =====================================================

    def record_updated(
        self,
        ticket_id: str,
        old_value=None,
        new_value=None,
        changed_by=None,
        description=None
    ):
        """
        Record a generic ticket update.
        """

        return self.add_event(

            ticket_id=ticket_id,

            event_type=HistoryAction.UPDATED,

            old_value=old_value,

            new_value=new_value,

            description=(
                description
                or
                "Ticket updated"
            ),

            changed_by=changed_by

        )

    # =====================================================
    # ASSIGNED
    # =====================================================

    def record_assigned(
        self,
        ticket_id: str,
        old_team=None,
        new_team=None,
        changed_by=None
    ):
        """
        Record initial or explicit assignment.
        """

        return self.add_event(

            ticket_id=ticket_id,

            event_type=HistoryAction.ASSIGNED,

            old_value=old_team,

            new_value=new_team,

            description=(
                f"Ticket assigned to {new_team}"
            ),

            changed_by=changed_by

        )

    # =====================================================
    # STATUS CHANGE
    # =====================================================

    def record_status_change(
        self,
        ticket_id: str,
        old_status,
        new_status,
        changed_by=None
    ):
        """
        Record ticket status transition.
        """

        return self.add_event(

            ticket_id=ticket_id,

            event_type=HistoryAction.STATUS_CHANGED,

            old_value=old_status,

            new_value=new_status,

            description=(
                f"Status changed from "
                f"{old_status} to {new_status}"
            ),

            changed_by=changed_by

        )

    # =====================================================
    # PRIORITY CHANGE
    # =====================================================

    def record_priority_change(
        self,
        ticket_id: str,
        old_priority,
        new_priority,
        changed_by=None
    ):
        """
        Record ticket priority change.
        """

        return self.add_event(

            ticket_id=ticket_id,

            event_type=HistoryAction.PRIORITY_CHANGED,

            old_value=old_priority,

            new_value=new_priority,

            description=(
                f"Priority changed from "
                f"{old_priority} to {new_priority}"
            ),

            changed_by=changed_by

        )

    # =====================================================
    # TEAM CHANGE
    # =====================================================

    def record_team_change(
        self,
        ticket_id: str,
        old_team,
        new_team,
        changed_by=None
    ):
        """
        Record support team change.
        """

        return self.add_event(

            ticket_id=ticket_id,

            event_type=HistoryAction.TEAM_CHANGED,

            old_value=old_team,

            new_value=new_team,

            description=(
                f"Team changed from "
                f"{old_team} to {new_team}"
            ),

            changed_by=changed_by

        )

    # =====================================================
    # RESOLVED
    # =====================================================

    def record_resolved(
        self,
        ticket_id: str,
        resolution=None,
        changed_by=None
    ):
        """
        Record ticket resolution.
        """

        return self.add_event(

            ticket_id=ticket_id,

            event_type=HistoryAction.RESOLVED,

            new_value=resolution,

            description="Ticket resolved",

            changed_by=changed_by

        )

    # =====================================================
    # CLOSED
    # =====================================================

    def record_closed(
        self,
        ticket_id: str,
        changed_by=None
    ):
        """
        Record ticket closure.
        """

        return self.add_event(

            ticket_id=ticket_id,

            event_type=HistoryAction.CLOSED,

            description="Ticket closed",

            changed_by=changed_by

        )

    # =====================================================
    # CANCELLED
    # =====================================================

    def record_cancelled(
        self,
        ticket_id: str,
        reason=None,
        changed_by=None
    ):
        """
        Record ticket cancellation.
        """

        return self.add_event(

            ticket_id=ticket_id,

            event_type=HistoryAction.CANCELLED,

            new_value=reason,

            description=(
                "Ticket cancelled"
                if not reason
                else
                f"Ticket cancelled: {reason}"
            ),

            changed_by=changed_by

        )

    # =====================================================
    # AI ANALYSIS
    # =====================================================

    def record_ai_analysis(
        self,
        ticket_id: str,
        analysis=None,
        changed_by="AI"
    ):
        """
        Record successful AI analysis.

        Only customer-safe analysis information should
        be passed here.
        """

        return self.add_event(

            ticket_id=ticket_id,

            event_type=HistoryAction.AI_ANALYZED,

            new_value=analysis,

            description="AI analysis completed",

            changed_by=changed_by

        )

    # =====================================================
    # GET HISTORY
    # =====================================================

    def get_ticket_history(
        self,
        ticket_id: str
    ):
        """
        Retrieve all history events for a ticket.

        Returns a predictable API structure.
        """

        try:

            history = (
                self.history_repository
                .get_history(ticket_id)
            )

            if history is None:
                history = []

            return {

                "success": True,

                "message": (
                    "Ticket history retrieved "
                    "successfully"
                ),

                "ticket_id": ticket_id,

                "history": history,

                "data": history,

                "total": len(history)

            }

        except Exception as error:

            return {

                "success": False,

                "message": (
                    "Failed to retrieve "
                    "ticket history"
                ),

                "ticket_id": ticket_id,

                "history": [],

                "data": [],

                "total": 0,

                "error": str(error)

            }