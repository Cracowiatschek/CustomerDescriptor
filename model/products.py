"""Products model definition."""
from datetime import datetime
from decimal import Decimal
from typing import List, Annotated, Literal, Optional

from pydantic import BaseModel, Field

from .cards import Card
from .transactions import Transaction
from .field_currency import CURRENCY_FIELD, CURRENCY


class Product(BaseModel):
    """Product data model."""
    is_active: bool = Field(alias="isActive", description="Whether the product is active")
    role: Literal["main", "co"] = Field(alias="role", description="The role of the product", default="main",
                                        examples=["main", "co"])
    start_date: datetime = Field(alias="startDate", description="The start date of the product")
    end_date: Optional[datetime] = Field(alias="endDate", description="The end date of the product")
    balance: Decimal = Field(alias="balance",
                             description="The balance of the product, if it is loan then balance will be below zero, "
                                         "ifit is service then balance will be zero, else above zero")

    currency: CURRENCY = CURRENCY_FIELD
    type: Literal["loan", "overdraft", "saving account", "deposit", "current account",
                  "currency account", "credit card", "mortgage", "retire account", "investment",
                  "service", 'insurance'] = Field(alias="type", description="The type of product",
                                                  examples=["loan", "current account", "service",])
    service_type: Optional[str] = Field(alias="serviceType", description="The type of service if known")
    cards: Optional[List[Card]] = Field(alias="cards", description="The cards associated with the product if known")
    transactions: Optional[List[Transaction]] = Field(alias="transactions",
                                                      description="The transactions associated with the product if known")