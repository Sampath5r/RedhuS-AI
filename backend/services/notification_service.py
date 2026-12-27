"""
Notification Service
RedhuS AI v2.0

Responsibilities:
- Create application notifications
- Notify about AI analysis
- Notify ticket assignment
- Notify duplicate detection
- Notify priority changes
- Notify ticket resolution
- Retrieve notifications
- Manage read/unread state

Architecture:

TicketService
      ↓
DecisionService
      ↓
NotificationService
      ↓
NotificationRepository
      ↓
MySQL
"""

from models.notification_models import (
    Notification,
    NotificationType
)

from repositories.notification_repository import (
    NotificationRepository
)

from utils import (
    generate_id,
    logger
)


class NotificationService:


    # =================================================
    # INITIALIZATION
    # =================================================

    def __init__(self):

        self.repository = (
            NotificationRepository()
        )


    # =================================================
    # CREATE GENERIC NOTIFICATION
    # =================================================

    def create_notification(

        self,

        title,

        message,

        notification_type,

        ticket_id=None

    ):

        try:

            notification = Notification(

                notification_id=generate_id(
                    "NTF"
                ),

                title=title,

                message=message,

                notification_type=(
                    notification_type
                ),

                ticket_id=ticket_id

            )

            return self.repository.create_notification(
                notification
            )

        except Exception as error:

            logger.exception(
                error
            )

            return None


    # =================================================
    # AI ANALYSIS COMPLETED
    # =================================================

    def notify_ai_analysis(
            self,
            ticket_id
    ):

        return self.create_notification(

            title="AI Analysis Completed",

            message=(
                f"AI analyzed ticket "
                f"{ticket_id}."
            ),

            notification_type=(
                NotificationType.AI_ANALYZED
            ),

            ticket_id=ticket_id

        )


    # =================================================
    # TICKET ASSIGNED
    # =================================================

    def notify_assignment(

        self,

        ticket_id,

        team

    ):

        return self.create_notification(

            title="Ticket Assigned",

            message=(
                f"Ticket {ticket_id} "
                f"was assigned to "
                f"{team}."
            ),

            notification_type=(
                NotificationType.TICKET_ASSIGNED
            ),

            ticket_id=ticket_id

        )


    # =================================================
    # DUPLICATE DETECTED
    # =================================================

    def notify_duplicate(

        self,

        ticket_id,

        duplicate_ticket_id

    ):

        return self.create_notification(

            title="Duplicate Ticket Detected",

            message=(
                f"Ticket {ticket_id} "
                f"appears similar to "
                f"{duplicate_ticket_id}."
            ),

            notification_type=(
                NotificationType.DUPLICATE_DETECTED
            ),

            ticket_id=ticket_id

        )


    # =================================================
    # PRIORITY UPDATED
    # =================================================

    def notify_priority(

        self,

        ticket_id,

        priority

    ):

        return self.create_notification(

            title="Priority Updated",

            message=(
                f"Ticket {ticket_id} "
                f"was assigned "
                f"{priority} priority."
            ),

            notification_type=(
                NotificationType.PRIORITY_UPDATED
            ),

            ticket_id=ticket_id

        )


    # =================================================
    # TICKET RESOLVED
    # =================================================

    def notify_resolution(
            self,
            ticket_id
    ):

        return self.create_notification(

            title="Ticket Resolved",

            message=(
                f"Ticket {ticket_id} "
                f"has been resolved."
            ),

            notification_type=(
                NotificationType.TICKET_RESOLVED
            ),

            ticket_id=ticket_id

        )


    # =================================================
    # GET NOTIFICATIONS
    # =================================================

    def get_notifications(
            self,
            limit=50
    ):

        try:

            notifications = (
                self.repository
                .get_notifications(
                    limit
                )
            )

            return {

                "success": True,

                "message":
                    "Notifications retrieved",

                "data":
                    notifications,

                "error":
                    None

            }

        except Exception as error:

            logger.exception(
                error
            )

            return {

                "success": False,

                "message":
                    "Failed to retrieve notifications",

                "data":
                    [],

                "error":
                    str(error)

            }


    # =================================================
    # GET UNREAD
    # =================================================

    def get_unread_notifications(
            self,
            limit=50
    ):

        try:

            notifications = (
                self.repository
                .get_unread_notifications(
                    limit
                )
            )

            return {

                "success": True,

                "message":
                    "Unread notifications retrieved",

                "data":
                    notifications,

                "error":
                    None

            }

        except Exception as error:

            logger.exception(
                error
            )

            return {

                "success": False,

                "message":
                    "Failed to retrieve unread notifications",

                "data":
                    [],

                "error":
                    str(error)

            }


    # =================================================
    # UNREAD COUNT
    # =================================================

    def get_unread_count(self):

        try:

            count = (
                self.repository
                .count_unread()
            )

            return {

                "success": True,

                "count": count

            }

        except Exception as error:

            logger.exception(
                error
            )

            return {

                "success": False,

                "count": 0,

                "error": str(error)

            }


    # =================================================
    # MARK READ
    # =================================================

    def mark_as_read(
            self,
            notification_id
    ):

        try:

            self.repository.mark_as_read(
                notification_id
            )

            return {

                "success": True,

                "message":
                    "Notification marked as read"

            }

        except Exception as error:

            logger.exception(
                error
            )

            return {

                "success": False,

                "message":
                    "Failed to mark notification as read",

                "error":
                    str(error)

            }


    # =================================================
    # MARK ALL READ
    # =================================================

    def mark_all_as_read(self):

        try:

            self.repository.mark_all_as_read()

            return {

                "success": True,

                "message":
                    "All notifications marked as read"

            }

        except Exception as error:

            logger.exception(
                error
            )

            return {

                "success": False,

                "message":
                    "Failed to mark notifications as read",

                "error":
                    str(error)

            }