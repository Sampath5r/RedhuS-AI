"""
Notification Repository
RedhuS AI v2.0

Responsibilities:
- Create notifications
- Retrieve notifications
- Retrieve unread notifications
- Count unread notifications
- Mark notification as read
- Mark all notifications as read
- Delete notification
"""

from database import (
    fetch_one,
    fetch_all,
    execute_query
)

from models.notification_models import (
    Notification
)


class NotificationRepository:

    # =================================================
    # CREATE NOTIFICATION
    # =================================================

    def create_notification(
        self,
        notification: Notification
    ):

        query = """

        INSERT INTO notifications
        (
            notification_id,
            title,
            message,
            notification_type,
            ticket_id,
            is_read,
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
            %s
        )

        """

        params = (

            notification.notification_id,

            notification.title,

            notification.message,

            notification.notification_type,

            notification.ticket_id,

            notification.is_read,

            notification.created_at

        )

        execute_query(
            query,
            params
        )

        return notification

    # =================================================
    # GET ALL NOTIFICATIONS
    # =================================================

    def get_notifications(
        self,
        limit=50
    ):

        query = """

        SELECT

            notification_id,
            title,
            message,
            notification_type,
            ticket_id,
            is_read,
            created_at

        FROM notifications

        ORDER BY created_at DESC

        LIMIT %s

        """

        return fetch_all(

            query,

            (
                limit,
            )

        )

    # =================================================
    # GET UNREAD NOTIFICATIONS
    # =================================================

    def get_unread_notifications(
        self,
        limit=50
    ):

        query = """

        SELECT

            notification_id,
            title,
            message,
            notification_type,
            ticket_id,
            is_read,
            created_at

        FROM notifications

        WHERE is_read = FALSE

        ORDER BY created_at DESC

        LIMIT %s

        """

        return fetch_all(

            query,

            (
                limit,
            )

        )

    # =================================================
    # COUNT UNREAD
    # =================================================

    def count_unread(self):

        query = """

        SELECT
            COUNT(*) AS count

        FROM notifications

        WHERE is_read = FALSE

        """

        result = fetch_one(
            query
        )

        if not result:

            return 0

        return result.get(
            "count",
            0
        )

    # =================================================
    # GET NOTIFICATION BY ID
    # =================================================

    def get_notification_by_id(
        self,
        notification_id
    ):

        query = """

        SELECT

            notification_id,
            title,
            message,
            notification_type,
            ticket_id,
            is_read,
            created_at

        FROM notifications

        WHERE notification_id = %s

        """

        return fetch_one(

            query,

            (
                notification_id,
            )

        )

    # =================================================
    # MARK AS READ
    # =================================================

    def mark_as_read(
        self,
        notification_id
    ):

        query = """

        UPDATE notifications

        SET
            is_read = TRUE

        WHERE notification_id = %s

        """

        execute_query(

            query,

            (
                notification_id,
            )

        )

        return True

    # =================================================
    # MARK ALL AS READ
    # =================================================

    def mark_all_as_read(self):

        query = """

        UPDATE notifications

        SET
            is_read = TRUE

        WHERE is_read = FALSE

        """

        execute_query(
            query
        )

        return True

    # =================================================
    # DELETE NOTIFICATION
    # =================================================

    def delete_notification(
        self,
        notification_id
    ):

        query = """

        DELETE FROM notifications

        WHERE notification_id = %s

        """

        execute_query(

            query,

            (
                notification_id,
            )

        )

        return True

    # =================================================
    # DELETE ALL READ NOTIFICATIONS
    # =================================================

    def delete_read_notifications(self):

        query = """

        DELETE FROM notifications

        WHERE is_read = TRUE

        """

        execute_query(
            query
        )

        return True