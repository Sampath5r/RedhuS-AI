"""
RedhuS AI v2.0

Ticket Repository
Phase 3.9

Responsible for ticket persistence.
"""

import json

from typing import (
    Any,
    Dict
)

from database import (
    execute_query,
    fetch_all,
    fetch_one
)


class TicketRepository:

    # =====================================================
    # SERIALIZATION
    # =====================================================

    @staticmethod
    def _serialize_json_value(
        value
    ):

        if value is None:

            return None

        if isinstance(
            value,
            (dict, list)
        ):

            return json.dumps(
                value,
                ensure_ascii=False,
                default=str
            )

        return value

    # =====================================================
    # CREATE
    # =====================================================

    def create_ticket(
        self,
        ticket
    ):

        query = """
        INSERT INTO tickets
        (
            ticket_id,
            title,
            description,
            category,
            priority,
            status,
            assigned_team,
            created_by,
            resolution,
            duplicate_ticket_id,
            ai_summary,
            rag_context,
            created_at,
            updated_at,
            closed_at
        )
        VALUES
        (
            %s,
            %s,
            %s,
            %s,
            %s,
            %s,
            %s,
            %s,
            %s,
            %s,
            %s,
            %s,
            NOW(),
            NOW(),
            %s
        )
        """

        params = (

            ticket.ticket_id,

            ticket.title,

            ticket.description,

            ticket.category,

            ticket.priority,

            ticket.status,

            ticket.assigned_team,

            ticket.created_by,

            ticket.resolution,

            ticket.duplicate_ticket_id,

            ticket.ai_summary,

            self._serialize_json_value(
                ticket.rag_context
            ),

            ticket.closed_at

        )

        return execute_query(
            query,
            params
        )

    # =====================================================
    # GET TICKET
    # =====================================================

    def get_ticket(
        self,
        ticket_id: str
    ):

        query = """
        SELECT
            ticket_id,
            title,
            description,
            category,
            priority,
            status,
            assigned_team,
            created_by,
            resolution,
            duplicate_ticket_id,
            ai_summary,
            rag_context,
            created_at,
            updated_at,
            closed_at
        FROM tickets
        WHERE ticket_id = %s
        """

        return fetch_one(
            query,
            (ticket_id,)
        )

    # =====================================================
    # BACKWARD-COMPATIBLE GET
    # =====================================================

    def get_ticket_by_id(
        self,
        ticket_id: str
    ):

        return self.get_ticket(
            ticket_id
        )

    # =====================================================
    # GET ALL
    # =====================================================

    def get_all_tickets(
        self
    ):

        query = """
        SELECT
            ticket_id,
            title,
            description,
            category,
            priority,
            status,
            assigned_team,
            created_by,
            resolution,
            duplicate_ticket_id,
            ai_summary,
            rag_context,
            created_at,
            updated_at,
            closed_at
        FROM tickets
        ORDER BY created_at DESC
        """

        return fetch_all(
            query
        )

    # =====================================================
    # UPDATE
    # =====================================================

    def update_ticket(
        self,
        ticket_id: str,
        updates: Dict[str, Any]
    ):

        if not updates:

            return False

        allowed_fields = {

            "title",

            "description",

            "category",

            "priority",

            "status",

            "assigned_team",

            "resolution",

            "duplicate_ticket_id",

            "ai_summary",

            "rag_context",

            "closed_at"

        }

        fields = []

        values = []

        for field, value in updates.items():

            if field not in allowed_fields:

                continue

            fields.append(
                f"{field} = %s"
            )

            if field == "rag_context":

                value = self._serialize_json_value(
                    value
                )

            values.append(
                value
            )

        if not fields:

            return False

        fields.append(
            "updated_at = NOW()"
        )

        values.append(
            ticket_id
        )

        query = f"""
        UPDATE tickets
        SET
            {", ".join(fields)}
        WHERE ticket_id = %s
        """

        return execute_query(
            query,
            tuple(values)
        )

    # =====================================================
    # UPDATE STATUS
    # =====================================================

    def update_status(
        self,
        ticket_id: str,
        status: str
    ):

        if status == "CLOSED":

            query = """
            UPDATE tickets
            SET
                status = %s,
                closed_at = NOW(),
                updated_at = NOW()
            WHERE ticket_id = %s
            """

            return execute_query(
                query,
                (
                    status,
                    ticket_id
                )
            )

        if status == "CANCELLED":

            query = """
            UPDATE tickets
            SET
                status = %s,
                closed_at = NULL,
                updated_at = NOW()
            WHERE ticket_id = %s
            """

            return execute_query(
                query,
                (
                    status,
                    ticket_id
                )
            )

        query = """
        UPDATE tickets
        SET
            status = %s,
            closed_at = NULL,
            updated_at = NOW()
        WHERE ticket_id = %s
        """

        return execute_query(
            query,
            (
                status,
                ticket_id
            )
        )

    # =====================================================
    # UPDATE PRIORITY
    # =====================================================

    def update_priority(
        self,
        ticket_id: str,
        priority: str
    ):

        query = """
        UPDATE tickets
        SET
            priority = %s,
            updated_at = NOW()
        WHERE ticket_id = %s
        """

        return execute_query(
            query,
            (
                priority,
                ticket_id
            )
        )

    # =====================================================
    # ASSIGN TEAM
    # =====================================================

    def assign_team(
        self,
        ticket_id: str,
        assigned_team: str
    ):

        query = """
        UPDATE tickets
        SET
            assigned_team = %s,
            updated_at = NOW()
        WHERE ticket_id = %s
        """

        return execute_query(
            query,
            (
                assigned_team,
                ticket_id
            )
        )

    # =====================================================
    # DELETE
    # =====================================================

    def delete_ticket(
        self,
        ticket_id: str
    ):

        query = """
        DELETE FROM tickets
        WHERE ticket_id = %s
        """

        return execute_query(
            query,
            (
                ticket_id,
            )
        )