from pydantic import BaseModel, ConfigDict, Field
from typing import Literal


class CustomerSupportTicket(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(
    min_length=1,
    description="Customer's name. Use 'Not provided' if unknown."
)
    category: Literal[
        "Billing",
        "Delivery",
        "Technical Support",
        "General Inquiry"
    ]

    priority: Literal["High", "Medium", "Low"]

    sentiment: Literal[
        "Positive",
        "Negative",
        "Neutral"
    ]

    summary: str = Field(min_length=10)
    suggested_response: str = Field(
    min_length=30,
    description="A helpful and complete response to the customer."
)