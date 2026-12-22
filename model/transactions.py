"""Transactions model definition."""
from datetime import datetime
from decimal import Decimal
from typing import Optional, Literal
from pydantic import BaseModel, Field
from .field_currency import CURRENCY_FIELD, CURRENCY

class Transaction(BaseModel):
    """Transaction data model."""
    timestamp: datetime = Field(alias="timestamp", description="The time the transaction was made")
    amount: Decimal = Field(alias="amount", description="The amount of the transaction")
    type: Literal["card", "standard", "GooglePay", "ApplePay", "mobile", "other"] = Field(alias="type",
                                                                                          description="The type of transaction",
                                                                                          examples=["card", "standard", "GooglePay", "ApplePay", "mobile", "other"])
    category: str = Field(alias="category", description="The category of the transaction", examples=["airport",
                                                                                                     "medic store"])
    currency: CURRENCY = CURRENCY_FIELD
    is_outgoing: bool = Field(alias="isOutgoing", description="Whether the transaction is outgoing")