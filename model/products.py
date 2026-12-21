from datetime import datetime
from decimal import Decimal
from typing import List

from pydantic import BaseModel

from model.cards import Card
from model.transactions import Transaction



class Product(BaseModel):
    is_active: bool
    start_date: datetime
    end_date: datetime | None
    balance: Decimal
    currency: str
    type: str
    cards: List[Card]
    transactions: List[Transaction]