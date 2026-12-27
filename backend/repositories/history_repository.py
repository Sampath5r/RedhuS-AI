"""
RedhuS AI v2.0

History Repository
Phase 3.9

Handles ticket lifecycle history persistence.
"""

import json

from database import (
    execute_query,
    fetch_all
)


class HistoryRepository:

    # =====================================================
    # ADD HISTORY
    # =====================================================

    def add_history(
        self,
        history
    ):

        query = """
        INSERT INTO ticket_history
        (
            ticket_id,
            event_type,
            old_value,
            new_value,
            description,
            changed_by,
            created_at
        )
        VALUES
        (
            %s,
            %s,
            %s,
            %s,
            %s,
            %s,
            NOW()
        )
        """

        params = (

            history.ticket_id,

            history.event_type,

            self._serialize_value(
                history.old_value
            ),

            self._serialize_value(
                history.new_value
            ),

            history.description,

            history.changed_by

        )

        return execute_query(
            query,
            params
        )

    # =====================================================
    # GET HISTORY
    # =====================================================

    def get_history(
        self,
        ticket_id: str
    ):

        query = """
        SELECT
            history_id,
            ticket_id,
            event_type,
            old_value,
            new_value,
            description,
            changed_by,
            created_at
        FROM ticket_history
        WHERE ticket_id = %s
        ORDER BY
            created_at ASC,
            history_id ASC
        """

        return fetch_all(
            query,
            (
                ticket_id,
            )
        )

    # =====================================================
    # SERIALIZE
    # =====================================================

    @staticmethod
    def _serialize_value(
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

        return str(value)