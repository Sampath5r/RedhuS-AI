"""
RedhuS AI v2.0

FastAPI Application Layer
-------------------------------------------------

Responsibilities:
- Health check
- Ticket creation
- Ticket listing
- Ticket retrieval
- Ticket updates
- Ticket history
- Analytics
- Notification management
- Notification count management

Frontend:
React + Vite
http://localhost:5173

Phase 3.9:
- Complete ticket lifecycle
- Ticket history
- Notification management
- Notification count compatibility
"""


# =========================================================
# FASTAPI
# =========================================================

from fastapi import (
    FastAPI
)

from fastapi.middleware.cors import (
    CORSMiddleware
)

from pydantic import (
    BaseModel
)


# =========================================================
# SERVICES
# =========================================================

from services.ticket_service import (
    TicketService
)

from services.history_service import (
    HistoryService
)

from services.analytics_service import (
    AnalyticsService
)

from services.notification_service import (
    NotificationService
)


# =========================================================
# REPOSITORIES
# =========================================================

from repositories.history_repository import (
    HistoryRepository
)


# =========================================================
# MODELS
# =========================================================

from models.ticket_models import (
    TicketCreateRequest
)


# =========================================================
# APPLICATION
# =========================================================

app = FastAPI(

    title="RedhuS AI",

    description=(
        "Autonomous AI Service Desk "
        "using GenAI, Vector RAG and "
        "Intelligent Decision Engine"
    ),

    version="2.0.0"

)


# =========================================================
# CORS
# =========================================================

app.add_middleware(

    CORSMiddleware,

    allow_origins=[

        "http://localhost:5173",

        "http://127.0.0.1:5173"

    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]

)


# =========================================================
# SERVICE INITIALIZATION
# =========================================================

ticket_service = TicketService()

history_repository = HistoryRepository()

history_service = HistoryService(
    history_repository
)

analytics_service = AnalyticsService()

notification_service = NotificationService()


# =========================================================
# REQUEST MODELS
# =========================================================


class TicketRequest(BaseModel):

    """
    API request model for creating a ticket.
    """

    title: str

    description: str

    created_by: str | None = None


class TicketUpdateRequest(BaseModel):

    """
    API request model for updating a ticket.

    All fields are optional so the frontend can
    update only the required ticket property.
    """

    title: str | None = None

    description: str | None = None

    category: str | None = None

    status: str | None = None

    priority: str | None = None

    assigned_team: str | None = None

    resolution: str | None = None

    changed_by: str | None = None


# =========================================================
# HOME
# =========================================================

@app.get("/")
def home():

    return {

        "application": "RedhuS AI",

        "version": "2.0.0",

        "status": "running"

    }


# =========================================================
# HEALTH
# =========================================================

@app.get("/health")
def health_check():

    return {

        "success": True,

        "application": "RedhuS AI",

        "version": "2.0.0",

        "status": "healthy"

    }


# =========================================================
# CREATE TICKET
# =========================================================

@app.post("/tickets/create")
def create_ticket(

    request: TicketRequest

):

    try:

        # -------------------------------------------------
        # Convert API request into domain request model
        # -------------------------------------------------

        ticket_request = TicketCreateRequest(

            title=request.title,

            description=request.description,

            created_by=request.created_by

        )


        # -------------------------------------------------
        # Delegate ticket creation to TicketService
        # -------------------------------------------------

        return ticket_service.create_ticket(

            ticket_request

        )


    except Exception as error:

        return {

            "success": False,

            "message": (
                "Ticket creation failed"
            ),

            "data": None,

            "error": str(error)

        }


# =========================================================
# GET ALL TICKETS
# =========================================================

@app.get("/tickets")
def get_all_tickets():

    try:

        tickets = (

            ticket_service

            .ticket_repository

            .get_all_tickets()

        )


        return {

            "success": True,

            "message": (
                "Tickets retrieved successfully"
            ),

            "data": tickets,

            "total": len(
                tickets or []
            ),

            "error": None

        }


    except Exception as error:

        return {

            "success": False,

            "message": (
                "Failed retrieving tickets"
            ),

            "data": [],

            "total": 0,

            "error": str(error)

        }


# =========================================================
# GET TICKET BY ID
# =========================================================

@app.get("/tickets/{ticket_id}")
def get_ticket(

    ticket_id: str

):

    return ticket_service.get_ticket(

        ticket_id

    )


# =========================================================
# UPDATE TICKET
# =========================================================

@app.put("/tickets/{ticket_id}")
def update_ticket(

    ticket_id: str,

    request: TicketUpdateRequest

):

    updates = request.model_dump(

        exclude_none=True

    )


    return ticket_service.update_ticket(

        ticket_id,

        updates

    )


# =========================================================
# TICKET HISTORY
# =========================================================

@app.get("/tickets/{ticket_id}/history")
def ticket_history(

    ticket_id: str

):

    return history_service.get_ticket_history(

        ticket_id

    )


# =========================================================
# ANALYTICS
# =========================================================

@app.get("/analytics")
def analytics():

    return analytics_service.get_dashboard_metrics()


# =========================================================
# =========================================================
# NOTIFICATION APIs
# =========================================================
# =========================================================


# =========================================================
# GET ALL NOTIFICATIONS
# =========================================================

@app.get("/notifications")
def get_notifications():

    return notification_service.get_notifications()


# =========================================================
# GET UNREAD NOTIFICATIONS
# =========================================================

@app.get("/notifications/unread")
def get_unread_notifications():

    return (

        notification_service

        .get_unread_notifications()

    )


# =========================================================
# GET UNREAD NOTIFICATION COUNT
# =========================================================
#
# Existing backend endpoint.
#
# Kept for backward compatibility.
#
# Frontend-compatible endpoint is also provided below:
#
#     /notifications/count
#
# =========================================================

@app.get("/notifications/unread-count")
def get_unread_count():

    return (

        notification_service

        .get_unread_count()

    )


# =========================================================
# GET NOTIFICATION COUNT
# =========================================================
#
# IMPORTANT:
#
# The React frontend currently requests:
#
#     GET /notifications/count
#
# Previously this route did not exist, causing:
#
#     404 Not Found
#
# This endpoint uses the same unread-count service
# method so both API contracts return the same result.
#
# =========================================================

@app.get("/notifications/count")
def get_notification_count():

    return (

        notification_service

        .get_unread_count()

    )


# =========================================================
# MARK SINGLE NOTIFICATION AS READ
# =========================================================

@app.put(
    "/notifications/{notification_id}/read"
)
def mark_notification_as_read(

    notification_id: str

):

    return (

        notification_service

        .mark_as_read(

            notification_id

        )

    )


# =========================================================
# MARK ALL NOTIFICATIONS AS READ
# =========================================================

@app.put(
    "/notifications/read-all"
)
def mark_all_notifications_as_read():

    return (

        notification_service

        .mark_all_as_read()

    )