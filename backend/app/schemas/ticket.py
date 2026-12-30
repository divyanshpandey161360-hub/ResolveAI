
from typing import Literal, Optional
from pydantic import BaseModel, Field


class TicketClassification(BaseModel):

    category: Literal[
        "payment",
        "order",
        "delivery",
        "refund",
        "account_access",
        "product_quality",
        "technical",
        "other"
    ] = Field(description="Category of the customer complaint")

    priority: Literal[
        "low",
        "medium",
        "high",
        "critical"
    ] = Field(description="Urgency of the complaint")

    sentiment: Literal[
        "positive",
        "neutral",
        "negative",
        "frustrated"
    ] = Field(description="Customer's emotional tone")

    issue_summary: str = Field(
        description="A short summary of the customer's problem"
    )

    requires_escalation: bool = Field(
        description="Whether the ticket needs human escalation"
    )

    escalation_reason: Optional[str] = Field(
        default=None,
        description="Reason for escalation, if required"
    )
