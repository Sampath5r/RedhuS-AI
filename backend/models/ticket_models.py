"""
Ticket Models
RedhuS AI v2.0

Phase 3.9
Ticket Lifecycle & Action Intelligence

Contains:
- Ticket domain model
- Ticket creation request
- Ticket update request
- AI analysis models
- Duplicate detection models
- Similar incident models
- Ticket history models
- Analytics models
- Standard service response model
"""

from typing import (
    Any,
    List,
    Optional
)

from datetime import datetime

from pydantic import (
    BaseModel,
    Field,
    ConfigDict
)


# =========================================================
# TICKET MODEL
# =========================================================

class Ticket(BaseModel):

    model_config = ConfigDict(
        from_attributes=True
    )

    ticket_id: str

    title: str

    description: str

    category: Optional[str] = None

    priority: Optional[str] = None

    status: Optional[str] = None

    assigned_team: Optional[str] = None

    created_by: Optional[str] = None

    resolution: Optional[str] = None

    duplicate_ticket_id: Optional[str] = None

    ai_summary: Optional[str] = None

    rag_context: Optional[Any] = None

    created_at: Optional[datetime] = None

    updated_at: Optional[datetime] = None

    closed_at: Optional[datetime] = None


# =========================================================
# CREATE REQUEST
# =========================================================

class TicketCreateRequest(BaseModel):

    title: str = Field(
        ...,
        min_length=1,
        max_length=255
    )

    description: str = Field(
        ...,
        min_length=1
    )

    created_by: Optional[str] = Field(
        default=None,
        max_length=100
    )


# =========================================================
# UPDATE REQUEST
# =========================================================

class TicketUpdateRequest(BaseModel):

    title: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=255
    )

    description: Optional[str] = Field(
        default=None,
        min_length=1
    )

    category: Optional[str] = Field(
        default=None,
        max_length=100
    )

    priority: Optional[str] = Field(
        default=None,
        max_length=20
    )

    status: Optional[str] = Field(
        default=None,
        max_length=50
    )

    assigned_team: Optional[str] = Field(
        default=None,
        max_length=100
    )

    resolution: Optional[str] = None


# =========================================================
# AI ANALYSIS
# =========================================================

class TicketAIAnalysis(BaseModel):

    category: Optional[str] = None

    priority: Optional[str] = None

    assigned_team: Optional[str] = None

    summary: Optional[str] = None

    resolution: Optional[str] = None

    confidence: float = 0.0

    reasoning: Optional[Any] = None

    troubleshooting_steps: List[str] = Field(
        default_factory=list
    )

    rag_context: Optional[Any] = None


# =========================================================
# DUPLICATE RESULT
# =========================================================

class DuplicateResult(BaseModel):

    is_duplicate: bool = False

    duplicate_ticket_id: Optional[str] = None

    confidence: float = 0.0

    reason: Optional[str] = None


# =========================================================
# SIMILAR TICKET
# =========================================================

class SimilarTicket(BaseModel):

    ticket_id: str

    title: Optional[str] = None

    description: Optional[str] = None

    category: Optional[str] = None

    priority: Optional[str] = None

    status: Optional[str] = None

    assigned_team: Optional[str] = None

    resolution: Optional[str] = None

    similarity_score: float = 0.0


# =========================================================
# TICKET HISTORY
# =========================================================

class TicketHistory(BaseModel):

    history_id: Optional[int] = None

    ticket_id: str

    event_type: str

    old_value: Optional[Any] = None

    new_value: Optional[Any] = None

    description: Optional[str] = None

    changed_by: Optional[str] = None

    created_at: Optional[datetime] = None


# =========================================================
# HISTORY RESPONSE
# =========================================================

class TicketHistoryResponse(BaseModel):

    ticket_id: str

    history: List[TicketHistory] = Field(
        default_factory=list
    )


# =========================================================
# ANALYTICS
# =========================================================

class TicketAnalytics(BaseModel):

    total_tickets: int = 0

    open_tickets: int = 0

    ai_analyzed_tickets: int = 0

    assigned_tickets: int = 0

    in_progress_tickets: int = 0

    resolved_tickets: int = 0

    closed_tickets: int = 0

    cancelled_tickets: int = 0

    high_priority_tickets: int = 0

    medium_priority_tickets: int = 0

    low_priority_tickets: int = 0


# =========================================================
# ACTION RESULT
# =========================================================

class TicketActionResult(BaseModel):

    success: bool = True

    ticket_id: str

    message: str

    action: Optional[str] = None

    ticket: Optional[Ticket] = None

    history: List[TicketHistory] = Field(
        default_factory=list
    )


# =========================================================
# SERVICE RESPONSE
# =========================================================

class ServiceResponse(BaseModel):

    success: bool = True

    message: str = ""

    data: Optional[Any] = None

    error: Optional[str] = None


# =========================================================
# TICKET DETAIL RESPONSE
# =========================================================

class TicketDetailResponse(BaseModel):

    success: bool = True

    message: str = "Ticket retrieved"

    data: Optional[Ticket] = None

    history: List[TicketHistory] = Field(
        default_factory=list
    )

    similar_tickets: List[SimilarTicket] = Field(
        default_factory=list
    )

    duplicate: Optional[DuplicateResult] = None


# =========================================================
# LIST RESPONSE
# =========================================================

class TicketListResponse(BaseModel):

    success: bool = True

    message: str = "Tickets retrieved"

    data: List[Ticket] = Field(
        default_factory=list
    )

    total: int = 0


# =========================================================
# AI RESPONSE
# =========================================================

class TicketAIResponse(BaseModel):

    success: bool = True

    message: str = "Ticket analyzed"

    ticket_id: str

    analysis: Optional[TicketAIAnalysis] = None

    duplicate: Optional[DuplicateResult] = None

    similar_tickets: List[SimilarTicket] = Field(
        default_factory=list
    )

    rag_context: Optional[Any] = None


# =========================================================
# STATUS UPDATE REQUEST
# =========================================================

class TicketStatusUpdateRequest(BaseModel):

    status: str = Field(
        ...,
        min_length=1,
        max_length=50
    )

    changed_by: Optional[str] = Field(
        default=None,
        max_length=100
    )

    note: Optional[str] = None


# =========================================================
# ASSIGNMENT REQUEST
# =========================================================

class TicketAssignmentRequest(BaseModel):

    assigned_team: str = Field(
        ...,
        min_length=1,
        max_length=100
    )

    changed_by: Optional[str] = Field(
        default=None,
        max_length=100
    )

    note: Optional[str] = None


# =========================================================
# PRIORITY REQUEST
# =========================================================

class TicketPriorityUpdateRequest(BaseModel):

    priority: str = Field(
        ...,
        min_length=1,
        max_length=20
    )

    changed_by: Optional[str] = Field(
        default=None,
        max_length=100
    )

    note: Optional[str] = None


# =========================================================
# RESOLUTION REQUEST
# =========================================================

class TicketResolutionRequest(BaseModel):

    resolution: str = Field(
        ...,
        min_length=1
    )

    changed_by: Optional[str] = Field(
        default=None,
        max_length=100
    )


# =========================================================
# CANCEL REQUEST
# =========================================================

class TicketCancelRequest(BaseModel):

    reason: Optional[str] = None

    changed_by: Optional[str] = Field(
        default=None,
        max_length=100
    )


# =========================================================
# LIFECYCLE STATE
# =========================================================

class TicketLifecycleState(BaseModel):

    ticket_id: str

    current_status: Optional[str] = None

    can_assign: bool = False

    can_start: bool = False

    can_resolve: bool = False

    can_close: bool = False

    can_cancel: bool = False

    can_reopen: bool = False


# =========================================================
# LIFECYCLE RESPONSE
# =========================================================

class TicketLifecycleResponse(BaseModel):

    success: bool = True

    message: str

    action: Optional[str] = None

    ticket: Optional[Ticket] = None

    lifecycle: Optional[TicketLifecycleState] = None

    history_event: Optional[TicketHistory] = None