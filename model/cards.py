"""Cards model definition."""
from datetime import datetime

from pydantic import BaseModel, Field
from typing import List, Optional
from .transactions import Transaction

class Card(BaseModel):
    """Card data model."""
    layout: Optional[str] = Field(alias="layout", description="Card layout if applicable")
    is_active: bool = Field(alias="is_active", description="Whether or not the card is active")
    start_date: datetime = Field(alias="start_date", description="Start date of the card")
    end_date: Optional[datetime] = Field(alias="end_date", description="End date of the card")
    transactions: Optional[List[Transaction]] = Field(alias="transactions", description="List of transactions")