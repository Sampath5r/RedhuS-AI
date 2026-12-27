"""
Ticket Service
RedhuS AI v2.0

Central Ticket Orchestrator
-------------------------------------------------

Responsibilities:
- Ticket creation
- AI analysis
- Priority intelligence
- Team recommendation
- Duplicate detection
- Similar incident intelligence
- Final decision reconciliation
- Ticket persistence
- Ticket lifecycle history
- Notification generation
- Ticket updates

IMPORTANT ARCHITECTURE:

TicketService
      |
      +--> Priority Service
      |
      +--> Team Recommendation
      |
      +--> Duplicate Detection
      |
      +--> Similar Incident Intelligence
      |
      +--> LLM Service
      |        |
      |        +--> RAG Service
      |                 |
      |                 +--> Vector Database
      |
      +--> Decision Service
      |
      +--> Ticket Repository
      |
      +--> History Service
      |        |
      |        +--> History Repository
      |
      +--> Notification Service
               |
               +--> Notification Repository

IMPORTANT:

- TicketService does NOT directly retrieve RAG.
- LLM Service owns RAG.
- Decision Service owns final reconciliation.
- HistoryService owns history creation.
- Notification failures must NEVER prevent successful
  ticket creation or update.
"""

import json


# =========================================================
# DOMAIN MODELS
# =========================================================

from models.ticket_models import (
    Ticket,
    TicketCreateRequest,
    ServiceResponse
)


# =========================================================
# REPOSITORIES
# =========================================================

from repositories.ticket_repository import (
    TicketRepository
)

from repositories.history_repository import (
    HistoryRepository
)


# =========================================================
# CONSTANTS
# =========================================================

from constants import (
    TicketStatus
)


# =========================================================
# VALIDATION
# =========================================================

from validators import (
    validate_ticket_data
)


# =========================================================
# UTILITIES
# =========================================================

from utils import (
    generate_id,
    logger
)


# =========================================================
# INTELLIGENCE SERVICES
# =========================================================

from services.priority_service import (
    predict_priority
)

from services.team_recommendation_service import (
    recommend_team
)

from services.duplicate_detector import (
    detect_duplicate
)

from services.similar_incident_service import (
    find_similar_tickets
)

from services.llm_service import (
    analyze_ticket
)

from services.decision_service import (
    make_final_decision
)


# =========================================================
# HISTORY SERVICE
# =========================================================

from services.history_service import (
    HistoryService
)


# =========================================================
# NOTIFICATION SERVICE
# =========================================================

from services.notification_service import (
    NotificationService
)


# =========================================================
# TICKET SERVICE
# =========================================================

class TicketService:

    # =====================================================
    # INITIALIZATION
    # =====================================================

    def __init__(self):

        self.ticket_repository = (
            TicketRepository()
        )

        self.history_repository = (
            HistoryRepository()
        )

        self.history_service = (
            HistoryService(
                self.history_repository
            )
        )

        self.notification_service = (
            NotificationService()
        )

    # =====================================================
    # CREATE TICKET
    # =====================================================

    def create_ticket(
        self,
        request: TicketCreateRequest
    ):

        try:

            # =================================================
            # 1. VALIDATE REQUEST
            # =================================================

            validate_ticket_data(
                request.model_dump()
            )

            # =================================================
            # 2. GENERATE TICKET ID
            # =================================================

            ticket_id = generate_id(
                "TKT"
            )

            description = (
                request.description
            )

            # =================================================
            # 3. PRIORITY INTELLIGENCE
            # =================================================

            priority_signal = None

            try:

                priority_signal = (
                    predict_priority(
                        description
                    )
                )

            except Exception as error:

                logger.exception(
                    error
                )

            # =================================================
            # 4. TEAM INTELLIGENCE
            # =================================================

            team_signal = None

            try:

                team_signal = (
                    recommend_team(
                        description
                    )
                )

            except Exception as error:

                logger.exception(
                    error
                )

            # =================================================
            # 5. DUPLICATE DETECTION
            # =================================================

            duplicate_result = None

            try:

                duplicate_result = (
                    detect_duplicate(
                        description
                    )
                )

            except Exception as error:

                logger.exception(
                    error
                )

            # =================================================
            # 6. SIMILAR INCIDENT INTELLIGENCE
            # =================================================

            similar_result = []

            try:

                similar_result = (
                    find_similar_tickets(
                        description
                    )
                )

            except Exception as error:

                logger.exception(
                    error
                )

            if not isinstance(
                similar_result,
                list
            ):

                similar_result = []

            # =================================================
            # 7. SPECIALIST SIGNALS
            # =================================================

            specialist_signals = {

                "priority":
                    priority_signal,

                "assigned_team":
                    team_signal,

                "duplicate":
                    duplicate_result,

                "similar":
                    similar_result

            }

            # =================================================
            # 8. SINGLE LLM ANALYSIS
            # =================================================

            ai_result = analyze_ticket(

                description,

                history="",

                specialist_signals=(
                    specialist_signals
                )

            )

            if not isinstance(
                ai_result,
                dict
            ):

                ai_result = {}

            # =================================================
            # 9. FINAL DECISION
            # =================================================

            final_decision = (
                make_final_decision(

                    ai_result=ai_result,

                    priority_signal=(
                        priority_signal
                    ),

                    team_signal=(
                        team_signal
                    ),

                    duplicate_result=(
                        duplicate_result
                    ),

                    similar_result=(
                        similar_result
                    )

                )
            )

            if not isinstance(
                final_decision,
                dict
            ):

                final_decision = {}

            # =================================================
            # 10. EXTRACT FINAL DECISION
            # =================================================

            ai_issue = (

                final_decision.get(
                    "issue"
                )

                or

                description

            )

            ai_category = (

                final_decision.get(
                    "category"
                )

                or

                "General"

            )

            final_priority = str(

                final_decision.get(
                    "priority",
                    "MEDIUM"
                )

            ).upper()

            # =================================================
            # 11. VALIDATE PRIORITY
            # =================================================

            allowed_priorities = {

                "LOW",
                "MEDIUM",
                "HIGH",
                "CRITICAL"

            }

            if final_priority not in (
                allowed_priorities
            ):

                final_priority = "MEDIUM"

            # =================================================
            # 12. FINAL TEAM
            # =================================================

            final_team = (

                final_decision.get(
                    "assigned_team"
                )

                or

                team_signal

                or

                "General Support"

            )

            final_team = str(
                final_team
            ).strip()

            if not final_team:

                final_team = (
                    "General Support"
                )

            # =================================================
            # 13. RESOLUTION
            # =================================================

            ai_resolution = (

                final_decision.get(
                    "resolution"
                )

                or

                ""

            )

            # =================================================
            # 14. TROUBLESHOOTING STEPS
            # =================================================

            troubleshooting_steps = (

                final_decision.get(
                    "troubleshooting_steps",
                    []
                )

            )

            if not isinstance(
                troubleshooting_steps,
                list
            ):

                troubleshooting_steps = [

                    str(
                        troubleshooting_steps
                    )

                ]

            troubleshooting_steps = [

                str(step).strip()

                for step
                in troubleshooting_steps

                if step is not None

                and str(step).strip()

            ]

            # =================================================
            # 15. CONFIDENCE
            # =================================================

            confidence = (

                final_decision.get(
                    "confidence",
                    0.50
                )

            )

            try:

                confidence = float(
                    confidence
                )

            except (
                ValueError,
                TypeError
            ):

                confidence = 0.50

            if confidence > 1:

                confidence = (
                    confidence / 100
                )

            confidence = max(

                0.0,

                min(
                    confidence,
                    1.0
                )

            )

            # =================================================
            # 16. REASONING
            # =================================================

            reasoning = (

                final_decision.get(
                    "reasoning",
                    {}
                )

            )

            if not isinstance(
                reasoning,
                dict
            ):

                reasoning = {}

            reasoning = {

                "issue_understanding":

                    reasoning.get(
                        "issue_understanding"
                    )

                    or

                    (
                        "AI identified the issue as: "
                        f"{ai_issue}"
                    ),

                "category_reasoning":

                    reasoning.get(
                        "category_reasoning"
                    )

                    or

                    (
                        "The category was selected "
                        "using available ticket "
                        "intelligence."
                    ),

                "priority_reasoning":

                    reasoning.get(
                        "priority_reasoning"
                    )

                    or

                    (
                        f"{final_priority} priority is "
                        "supported by the AI analysis "
                        "and the priority intelligence "
                        "signal based on the reported "
                        "impact and urgency."
                    ),

                "team_reasoning":

                    reasoning.get(
                        "team_reasoning"
                    )

                    or

                    (
                        f"{final_team} is supported by "
                        "the AI analysis and the "
                        "specialist team recommendation."
                    ),

                "resolution_reasoning":

                    reasoning.get(
                        "resolution_reasoning"
                    )

                    or

                    (
                        ai_resolution

                        or

                        "A safe fallback resolution "
                        "was provided because the "
                        "primary AI analysis could "
                        "not be completed."
                    )

            }

            # =================================================
            # 17. DUPLICATE TICKET ID
            # =================================================

            duplicate_ticket_id = (

                final_decision.get(
                    "duplicate_ticket_id"
                )

            )

            # =================================================
            # 18. DUPLICATE FALLBACK
            # =================================================

            if not duplicate_ticket_id:

                if isinstance(
                    duplicate_result,
                    dict
                ):

                    if duplicate_result.get(
                        "is_duplicate",
                        False
                    ):

                        similar_ticket = (

                            duplicate_result.get(
                                "similar_ticket",
                                {}
                            )

                        )

                        if isinstance(
                            similar_ticket,
                            dict
                        ):

                            duplicate_ticket_id = (
                                similar_ticket.get(
                                    "ticket_id"
                                )
                            )

                        if not duplicate_ticket_id:

                            duplicate_ticket_id = (
                                duplicate_result.get(
                                    "matched_ticket_id"
                                )
                            )

                        if not duplicate_ticket_id:

                            duplicate_ticket_id = (
                                duplicate_result.get(
                                    "duplicate_ticket_id"
                                )
                            )

            # =================================================
            # 19. AI SUMMARY
            # =================================================

            ai_summary_data = {

                "issue":
                    ai_issue,

                "category":
                    ai_category,

                "priority":
                    final_priority,

                "assigned_team":
                    final_team,

                "troubleshooting_steps":
                    troubleshooting_steps,

                "resolution":
                    ai_resolution,

                "confidence":
                    confidence,

                "reasoning":
                    reasoning

            }

            ai_summary = json.dumps(

                ai_summary_data,

                ensure_ascii=False

            )

            # =================================================
            # 20. BUILD TICKET OBJECT
            # =================================================

            ticket = Ticket(

                ticket_id=ticket_id,

                title=request.title,

                description=description,

                category=ai_category,

                priority=final_priority,

                status=TicketStatus.AI_ANALYZED,

                assigned_team=final_team,

                resolution=ai_resolution,

                created_by=request.created_by,

                duplicate_ticket_id=(
                    duplicate_ticket_id
                ),

                ai_summary=ai_summary,

                rag_context=None

            )

            # =================================================
            # 21. SAVE TICKET
            # =================================================

            created = (
                self.ticket_repository
                .create_ticket(
                    ticket
                )
            )

            if created is False:

                return ServiceResponse(

                    success=False,

                    message=(
                        "Ticket could not be "
                        "saved"
                    ),

                    error=(
                        "Database insert failed"
                    )

                )

            # =================================================
            # 22. HISTORY — CREATED
            # =================================================

            try:

                self.history_service.record_created(

                    ticket_id=ticket_id,

                    changed_by=(
                        request.created_by
                        or
                        "SYSTEM"
                    )

                )

            except Exception as history_error:

                logger.exception(
                    history_error
                )

                logger.warning(
                    "Ticket created successfully, "
                    "but CREATED history event "
                    "could not be recorded."
                )

            # =================================================
            # 23. HISTORY — AI ANALYZED
            # =================================================

            try:

                self.history_service.record_ai_analysis(

                    ticket_id=ticket_id,

                    analysis={

                        "category":
                            ai_category,

                        "priority":
                            final_priority,

                        "assigned_team":
                            final_team,

                        "confidence":
                            confidence

                    },

                    changed_by="AI"

                )

            except Exception as history_error:

                logger.exception(
                    history_error
                )

                logger.warning(
                    "Ticket created successfully, "
                    "but AI_ANALYZED history event "
                    "could not be recorded."
                )

            # =================================================
            # 24. NOTIFICATIONS
            # =================================================

            try:

                # ---------------------------------------------
                # AI analysis
                # ---------------------------------------------

                self.notification_service.notify_ai_analysis(

                    ticket_id

                )

                # ---------------------------------------------
                # Priority
                # ---------------------------------------------

                self.notification_service.notify_priority(

                    ticket_id,

                    final_priority

                )

                # ---------------------------------------------
                # Team assignment
                # ---------------------------------------------

                self.notification_service.notify_assignment(

                    ticket_id,

                    final_team

                )

                # ---------------------------------------------
                # Duplicate
                # ---------------------------------------------

                if duplicate_ticket_id:

                    self.notification_service.notify_duplicate(

                        ticket_id,

                        duplicate_ticket_id

                    )

            except Exception as notification_error:

                logger.exception(
                    notification_error
                )

                logger.warning(
                    "Ticket created successfully, "
                    "but notification generation "
                    "failed."
                )

            # =================================================
            # 25. RETURN
            # =================================================

            return ServiceResponse(

                success=True,

                message=(
                    "Ticket created successfully"
                ),

                data=ticket

            )

        except Exception as error:

            logger.exception(
                error
            )

            return ServiceResponse(

                success=False,

                message=(
                    "Ticket creation failed"
                ),

                error=str(error)

            )

    # =====================================================
    # GET TICKET
    # =====================================================

    def get_ticket(
        self,
        ticket_id: str
    ):

        try:

            ticket = (

                self.ticket_repository
                .get_ticket(
                    ticket_id
                )

            )

            if not ticket:

                return ServiceResponse(

                    success=False,

                    message="Ticket not found",

                    data=None

                )

            return ServiceResponse(

                success=True,

                message=(
                    "Ticket retrieved successfully"
                ),

                data=ticket

            )

        except Exception as error:

            logger.exception(
                error
            )

            return ServiceResponse(

                success=False,

                message=(
                    "Failed to retrieve ticket"
                ),

                error=str(error)

            )

    # =====================================================
    # UPDATE TICKET
    # =====================================================

    def update_ticket(
        self,
        ticket_id: str,
        updates
    ):

        try:

            if not isinstance(
                updates,
                dict
            ):

                return ServiceResponse(

                    success=False,

                    message=(
                        "Invalid update data"
                    )

                )

            # =================================================
            # 1. CHECK TICKET
            # =================================================

            current_ticket = (

                self.ticket_repository
                .get_ticket(
                    ticket_id
                )

            )

            if not current_ticket:

                return ServiceResponse(

                    success=False,

                    message="Ticket not found"

                )

            # =================================================
            # 2. COPY UPDATES
            # =================================================

            updates = dict(
                updates
            )

            # =================================================
            # 3. EXTRACT CHANGED BY
            # =================================================

            changed_by = (

                updates.pop(
                    "changed_by",
                    None
                )

                or

                "SYSTEM"

            )

            # =================================================
            # 4. REMOVE EMPTY UPDATE
            # =================================================

            if not updates:

                return ServiceResponse(

                    success=False,

                    message=(
                        "No ticket updates provided"
                    )

                )

            # =================================================
            # 5. CAPTURE OLD VALUES
            # =================================================

            old_values = {}

            for field in updates:

                if isinstance(
                    current_ticket,
                    dict
                ):

                    old_values[field] = (
                        current_ticket.get(
                            field
                        )
                    )

                else:

                    old_values[field] = getattr(

                        current_ticket,

                        field,

                        None

                    )

            # =================================================
            # 6. UPDATE DATABASE
            # =================================================

            updated = (

                self.ticket_repository
                .update_ticket(

                    ticket_id,

                    updates

                )

            )

            if not updated:

                return ServiceResponse(

                    success=False,

                    message=(
                        "Ticket update failed"
                    )

                )

            # =================================================
            # 7. HISTORY — GENERIC UPDATE
            # =================================================

            try:

                self.history_service.record_updated(

                    ticket_id=ticket_id,

                    old_value=old_values,

                    new_value=updates,

                    changed_by=changed_by

                )

            except Exception as history_error:

                logger.exception(
                    history_error
                )

            # =================================================
            # 8. PRIORITY HISTORY
            # =================================================

            if "priority" in updates:

                try:

                    self.history_service.record_priority_change(

                        ticket_id=ticket_id,

                        old_priority=(
                            old_values.get(
                                "priority"
                            )
                        ),

                        new_priority=(
                            updates.get(
                                "priority"
                            )
                        ),

                        changed_by=changed_by

                    )

                except Exception as history_error:

                    logger.exception(
                        history_error
                    )

            # =================================================
            # 9. TEAM HISTORY
            # =================================================

            if "assigned_team" in updates:

                try:

                    self.history_service.record_team_change(

                        ticket_id=ticket_id,

                        old_team=(
                            old_values.get(
                                "assigned_team"
                            )
                        ),

                        new_team=(
                            updates.get(
                                "assigned_team"
                            )
                        ),

                        changed_by=changed_by

                    )

                except Exception as history_error:

                    logger.exception(
                        history_error
                    )

            # =================================================
            # 10. STATUS HISTORY
            # =================================================

            if "status" in updates:

                try:

                    self.history_service.record_status_change(

                        ticket_id=ticket_id,

                        old_status=(
                            old_values.get(
                                "status"
                            )
                        ),

                        new_status=(
                            updates.get(
                                "status"
                            )
                        ),

                        changed_by=changed_by

                    )

                except Exception as history_error:

                    logger.exception(
                        history_error
                    )

            # =================================================
            # 11. RESOLUTION HISTORY
            # =================================================

            if "resolution" in updates:

                new_resolution = (
                    updates.get(
                        "resolution"
                    )
                )

                if new_resolution:

                    try:

                        self.history_service.record_resolved(

                            ticket_id=ticket_id,

                            resolution=(
                                new_resolution
                            ),

                            changed_by=changed_by

                        )

                    except Exception as history_error:

                        logger.exception(
                            history_error
                        )

            # =================================================
            # 12. NOTIFICATIONS
            # =================================================

            try:

                self.notification_service.create_notification(

                    title="Ticket Updated",

                    message=(
                        f"Ticket {ticket_id} "
                        "was updated."
                    ),

                    notification_type=(
                        "TICKET_UPDATED"
                    ),

                    ticket_id=ticket_id

                )

                # ---------------------------------------------
                # Priority
                # ---------------------------------------------

                if "priority" in updates:

                    self.notification_service.notify_priority(

                        ticket_id,

                        str(
                            updates["priority"]
                        ).upper()

                    )

                # ---------------------------------------------
                # Assignment
                # ---------------------------------------------

                if "assigned_team" in updates:

                    self.notification_service.notify_assignment(

                        ticket_id,

                        updates["assigned_team"]

                    )

                # ---------------------------------------------
                # Resolution
                # ---------------------------------------------

                if "resolution" in updates:

                    if updates.get(
                        "resolution"
                    ):

                        self.notification_service.notify_resolution(

                            ticket_id

                        )

                # ---------------------------------------------
                # Status
                # ---------------------------------------------

                status = str(

                    updates.get(
                        "status",
                        ""
                    )

                ).upper()

                if status == "RESOLVED":

                    self.notification_service.notify_resolution(

                        ticket_id

                    )

                elif status == "CLOSED":

                    self.notification_service.create_notification(

                        title="Ticket Closed",

                        message=(
                            f"Ticket {ticket_id} "
                            "has been closed."
                        ),

                        notification_type=(
                            "TICKET_CLOSED"
                        ),

                        ticket_id=ticket_id

                    )

                elif status == "CANCELLED":

                    self.notification_service.create_notification(

                        title="Ticket Cancelled",

                        message=(
                            f"Ticket {ticket_id} "
                            "has been cancelled."
                        ),

                        notification_type=(
                            "TICKET_CANCELLED"
                        ),

                        ticket_id=ticket_id

                    )

            except Exception as notification_error:

                logger.exception(
                    notification_error
                )

                logger.warning(
                    "Ticket update succeeded, "
                    "but notification generation "
                    "failed."
                )

            # =================================================
            # 13. GET UPDATED TICKET
            # =================================================

            updated_ticket = (

                self.ticket_repository
                .get_ticket(
                    ticket_id
                )

            )

            # =================================================
            # 14. RETURN
            # =================================================

            return ServiceResponse(

                success=True,

                message=(
                    "Ticket updated successfully"
                ),

                data=updated_ticket

            )

        except Exception as error:

            logger.exception(
                error
            )

            return ServiceResponse(

                success=False,

                message=(
                    "Ticket update failed"
                ),

                error=str(error)

            )