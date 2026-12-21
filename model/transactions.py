from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel

class Transaction(BaseModel):
    timestamp: datetime
    amount: Decimal
    currency: str
    is_outcome: bool
    transaction_type: str