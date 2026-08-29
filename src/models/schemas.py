from typing import Literal
from pydantic import BaseModel, Field

class OrderDetails(BaseModel):
    item: str = Field(description="The normalized name of the item")
    quantity: int = Field(default=1, description="Number of units ordered")
    unit_price: float = Field(description="Base price per unit")
    discount_pct: float = Field(default=0.0, description="Applied discount rate (0-100)")
    final_total: float = Field(description="Total cost after tax and discounts")

class RouterDecision(BaseModel):
    destination: Literal["database_search", "code_executor", "direct_response"] = Field(
        description="The targeted tool or agent flow selected for the query."
    )
    reasoning: str = Field(description="Step-by-step rationale for why this route was chosen.")
