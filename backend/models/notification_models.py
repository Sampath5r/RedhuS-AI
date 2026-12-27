"""
Notification Domain Models
RedhuS AI v2.0

Responsibilities:
- Notification domain model
- Notification types
- Notification response structure
- Safe serialization support

Architecture:

TicketService
      ↓
NotificationService
      ↓
NotificationRepository
      ↓
MySQL
      ↓
FastAPI
      ↓
React Notification Bell
"""


from dataclasses import (
    dataclass,
    field,
    asdict
)

from typing import (
    Optional,
    Any,
    Dict
)

from datetime import datetime


# =====================================================
# NOTIFICATION TYPES
# =====================================================

class NotificationType:

    # -------------------------------------------------
    # AI
    # -------------------------------------------------

    AI_ANALYZED = "AI_ANALYZED"


    # -------------------------------------------------
    # TICKET
    # -------------------------------------------------

    TICKET_CREATED = "TICKET_CREATED"

    TICKET_ASSIGNED = "TICKET_ASSIGNED"

    TICKET_UPDATED = "TICKET_UPDATED"

    TICKET_RESOLVED = "TICKET_RESOLVED"


    # -------------------------------------------------
    # INTELLIGENCE
    # -------------------------------------------------

    DUPLICATE_DETECTED = "DUPLICATE_DETECTED"

    PRIORITY_UPDATED = "PRIORITY_UPDATED"


    # -------------------------------------------------
    # SYSTEM
    # -------------------------------------------------

    SYSTEM = "SYSTEM"


# =====================================================
# NOTIFICATION MODEL
# =====================================================

@dataclass
class Notification:

    """
    Represents a single application notification.
    """

    notification_id: Optional[str] = None

    title: str = ""

    message: str = ""

    notification_type: str = (
        NotificationType.SYSTEM
    )

    ticket_id: Optional[str] = None

    is_read: bool = False

    created_at: datetime = field(
        default_factory=datetime.now
    )


    # =================================================
    # SERIALIZATION
    # =================================================

    def to_dict(self) -> Dict[str, Any]:

        """
        Convert notification into a JSON-safe
        dictionary for API responses.
        """

        data = asdict(self)

        # ---------------------------------------------
        # Convert datetime
        # ---------------------------------------------

        if isinstance(
            data.get("created_at"),
            datetime
        ):

            data["created_at"] = (
                data["created_at"]
                .isoformat()
            )

        return data


# =====================================================
# NOTIFICATION RESPONSE
# =====================================================

@dataclass
class NotificationResponse:

    """
    Standard response structure used by the
    notification service.
    """

    success: bool

    message: str

    data: Any = None

    error: Optional[str] = None

    count: int = 0


# =====================================================
# NOTIFICATION SUMMARY
# =====================================================

@dataclass
class NotificationSummary:

    """
    Lightweight notification information used
    by the frontend notification bell.
    """

    total: int = 0

    unread: int = 0

    read: int = 0


# =====================================================
# HELPER
# =====================================================

def notification_to_dict(
        notification
) -> Dict[str, Any]:

    """
    Safely convert a Notification object or
    dictionary into a frontend-friendly dictionary.
    """

    # -------------------------------------------------
    # Already dictionary
    # -------------------------------------------------

    if isinstance(
        notification,
        dict
    ):

        data = dict(
            notification
        )

    # -------------------------------------------------
    # Notification object
    # -------------------------------------------------

    elif isinstance(
        notification,
        Notification
    ):

        data = notification.to_dict()

    # -------------------------------------------------
    # Unknown object
    # -------------------------------------------------

    else:

        return {}


    # -------------------------------------------------
    # Normalize datetime
    # -------------------------------------------------

    created_at = data.get(
        "created_at"
    )

    if isinstance(
        created_at,
        datetime
    ):

        data["created_at"] = (
            created_at.isoformat()
        )


    # -------------------------------------------------
    # Normalize read state
    # -------------------------------------------------

    data["is_read"] = bool(
        data.get(
            "is_read",
            False
        )
    )


    return data