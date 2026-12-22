from datetime import datetime

from pydantic import BaseModel
from typing import List, Optional
from model.transactions import Transaction

class Card(BaseModel):
    layout: Optional[str]
    is_active: bool
    start_date: datetime
    end_date: datetime | None
    transactions: Optional[List[Transaction]]
