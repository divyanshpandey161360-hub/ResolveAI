
from pydantic import BaseModel, Field


class TicketCreateRequest(BaseModel):

    ticket: str = Field(
        min_length=10,
        max_length=5000,
        description="Customer's original complaint"
    )
