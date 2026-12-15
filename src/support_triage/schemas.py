from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

class TriageOutput(BaseModel):
    """Expected structured output from customer support message triage."""

    model_config = ConfigDict(extra="forbid")
    category: Literal[
        "order_issue",
        "billing_payment",
        "account_access",
        "product_issue",
        "technical_issue",
        "product_inquiry",
        "other",
        "unclear",
    ]

    priority: Literal["low", 'medium', "high", "unclear"]
    summary: str = Field(min_length=1)
