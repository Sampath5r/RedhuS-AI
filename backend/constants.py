"""
Application Constants
RedhuS AI v2.0

Central location for all fixed application values.

Phase 3.9:
- Complete ticket lifecycle
- Cancellation support
- Explicit history actions
- Lifecycle transition rules
- Backward-compatible aliases
"""


# =========================================================
# APPLICATION
# =========================================================

APP_NAME = "RedhuS AI"

APP_VERSION = "2.0.0"


# =========================================================
# TICKET STATUS
# =========================================================

class TicketStatus:

    OPEN = "OPEN"

    AI_ANALYZED = "AI_ANALYZED"

    ASSIGNED = "ASSIGNED"

    IN_PROGRESS = "IN_PROGRESS"

    RESOLVED = "RESOLVED"

    CLOSED = "CLOSED"

    CANCELLED = "CANCELLED"


# =========================================================
# VALID TICKET STATUSES
# =========================================================

VALID_TICKET_STATUSES = [

    TicketStatus.OPEN,

    TicketStatus.AI_ANALYZED,

    TicketStatus.ASSIGNED,

    TicketStatus.IN_PROGRESS,

    TicketStatus.RESOLVED,

    TicketStatus.CLOSED,

    TicketStatus.CANCELLED

]


# =========================================================
# TERMINAL TICKET STATUSES
# =========================================================

TERMINAL_TICKET_STATUSES = [

    TicketStatus.CLOSED,

    TicketStatus.CANCELLED

]


# =========================================================
# TICKET LIFECYCLE TRANSITIONS
# =========================================================

TICKET_STATUS_TRANSITIONS = {

    TicketStatus.OPEN: [

        TicketStatus.AI_ANALYZED,

        TicketStatus.ASSIGNED,

        TicketStatus.IN_PROGRESS,

        TicketStatus.CANCELLED

    ],

    TicketStatus.AI_ANALYZED: [

        TicketStatus.ASSIGNED,

        TicketStatus.IN_PROGRESS,

        TicketStatus.RESOLVED,

        TicketStatus.CANCELLED

    ],

    TicketStatus.ASSIGNED: [

        TicketStatus.IN_PROGRESS,

        TicketStatus.RESOLVED,

        TicketStatus.CANCELLED

    ],

    TicketStatus.IN_PROGRESS: [

        TicketStatus.RESOLVED,

        TicketStatus.CANCELLED

    ],

    TicketStatus.RESOLVED: [

        TicketStatus.CLOSED

    ],

    TicketStatus.CLOSED: [],

    TicketStatus.CANCELLED: []

}


# =========================================================
# PRIORITY
# =========================================================

class Priority:

    LOW = "LOW"

    MEDIUM = "MEDIUM"

    HIGH = "HIGH"

    CRITICAL = "CRITICAL"


# =========================================================
# BACKWARD COMPATIBILITY
# =========================================================

TicketPriority = Priority


# =========================================================
# VALID PRIORITIES
# =========================================================

VALID_PRIORITIES = [

    Priority.LOW,

    Priority.MEDIUM,

    Priority.HIGH,

    Priority.CRITICAL

]


# =========================================================
# SUPPORT TEAMS
# =========================================================

class SupportTeam:

    NETWORK = "Network Support"

    HARDWARE = "Hardware Support"

    SOFTWARE = "Software Support"

    SECURITY = "Security Team"

    APPLICATION = "Application Support"

    GENERAL = "General Support"


# =========================================================
# VALID SUPPORT TEAMS
# =========================================================

SUPPORT_TEAMS = [

    SupportTeam.NETWORK,

    SupportTeam.HARDWARE,

    SupportTeam.SOFTWARE,

    SupportTeam.SECURITY,

    SupportTeam.APPLICATION,

    SupportTeam.GENERAL

]


# =========================================================
# USER ROLES
# =========================================================

class UserRole:

    USER = "USER"

    SUPPORT_AGENT = "SUPPORT_AGENT"

    ADMIN = "ADMIN"


# =========================================================
# HISTORY ACTIONS
# =========================================================

class HistoryAction:

    CREATED = "CREATED"

    UPDATED = "UPDATED"

    ASSIGNED = "ASSIGNED"

    TEAM_CHANGED = "TEAM_CHANGED"

    STATUS_CHANGED = "STATUS_CHANGED"

    PRIORITY_CHANGED = "PRIORITY_CHANGED"

    RESOLVED = "RESOLVED"

    CLOSED = "CLOSED"

    CANCELLED = "CANCELLED"

    AI_ANALYZED = "AI_ANALYZED"


# =========================================================
# BACKWARD-COMPATIBLE HISTORY NAME
# =========================================================
#
# Older services may use HistoryEvent.
#
# Keep this alias so existing imports do not break.
# =========================================================

HistoryEvent = HistoryAction


# =========================================================
# AI CONSTANTS
# =========================================================

DEFAULT_AI_CONFIDENCE = 0.0

MAX_SIMILAR_TICKETS = 5

MAX_RAG_RESULTS = 5


# =========================================================
# ERROR MESSAGES
# =========================================================

class ErrorMessage:

    DATABASE_ERROR = "Database operation failed"

    INVALID_TICKET = "Invalid ticket data"

    TICKET_NOT_FOUND = "Ticket not found"

    AI_PROCESSING_ERROR = "AI processing failed"

    INVALID_STATUS = "Invalid ticket status"

    INVALID_PRIORITY = "Invalid ticket priority"

    INVALID_TEAM = "Invalid support team"

    INVALID_STATUS_TRANSITION = (
        "Invalid ticket status transition"
    )

    TERMINAL_TICKET = (
        "Ticket is already in a terminal state"
    )


# =========================================================
# SUCCESS MESSAGES
# =========================================================

class SuccessMessage:

    TICKET_CREATED = (
        "Ticket created successfully"
    )

    TICKET_RETRIEVED = (
        "Ticket retrieved successfully"
    )

    TICKETS_RETRIEVED = (
        "Tickets retrieved successfully"
    )

    TICKET_UPDATED = (
        "Ticket updated successfully"
    )

    TICKET_DELETED = (
        "Ticket deleted successfully"
    )

    AI_ANALYZED = (
        "Ticket analyzed successfully"
    )

    HISTORY_RETRIEVED = (
        "Ticket history retrieved successfully"
    )

    ANALYTICS_RETRIEVED = (
        "Analytics retrieved successfully"
    )


# =========================================================
# HELPER FUNCTIONS
# =========================================================

def is_valid_ticket_status(
    status: str
) -> bool:

    return status in VALID_TICKET_STATUSES


def is_valid_priority(
    priority: str
) -> bool:

    return priority in VALID_PRIORITIES


def is_valid_team(
    team: str
) -> bool:

    return team in SUPPORT_TEAMS


def is_terminal_status(
    status: str
) -> bool:

    return status in TERMINAL_TICKET_STATUSES


def is_valid_status_transition(
    current_status: str,
    new_status: str
) -> bool:

    if current_status == new_status:

        return True

    if current_status not in TICKET_STATUS_TRANSITIONS:

        return False

    return (
        new_status
        in TICKET_STATUS_TRANSITIONS[
            current_status
        ]
    )