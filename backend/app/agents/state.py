
from typing import TypedDict


class ResolveAIState(TypedDict):

    # Unique ID of the MongoDB ticket
    ticket_id: str

    # Original customer complaint
    ticket: str

    # Classification output
    classification: dict | None

    # Escalation information
    escalation_required: bool

    # Generated customer response
    response: str | None

    # Retrieved company documents
    sources: list[str]

    # Current workflow status
    status: str

    # Human review information
    human_review_decision: str | None

    human_review_note: str | None
