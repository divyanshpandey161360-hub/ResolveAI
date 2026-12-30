
from typing import Literal

from pydantic import BaseModel, Field


class TicketReviewRequest(BaseModel):

    decision: Literal["accepted", "dismissed"]

    note: str = Field(
        default="",
        max_length=1000,
        description="Additional comments from the reviewer"
    )
