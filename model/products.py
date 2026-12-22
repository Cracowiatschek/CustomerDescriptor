from datetime import datetime
from decimal import Decimal
from typing import List, Annotated

from pydantic import BaseModel, Field

from model.cards import Card
from model.transactions import Transaction
from model.field_currency import CURRENCY_FIELD, CURRENCY



class Product(BaseModel):
    id: Annotated[int, Field(ge = 1)]
    is_active: bool
    start_date: datetime
    end_date: datetime | None
    balance: Decimal
    currency: CURRENCY = CURRENCY_FIELD
    type: str
    cards: List[Card]
    transactions: List[Transaction]