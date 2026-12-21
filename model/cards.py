from datetime import datetime

from pydantic import BaseModel
from typing import List
from model.transactions import Transaction

class Card(BaseModel):
    layout: str
    is_active: bool
    start_date: datetime
    end_date: datetime | None
    transactions: List[Transaction]
