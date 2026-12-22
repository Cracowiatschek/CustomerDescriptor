from datetime import datetime
from decimal import Decimal
from typing import Optional, Literal
from pydantic import BaseModel
from model.field_currency import CURRENCY_FIELD, CURRENCY

class Transaction(BaseModel):
    timestamp: datetime
    amount: Decimal
    type: Literal["card", "standard", "GooglePay", "ApplePay", "mobile", "other"]
    currency: CURRENCY = CURRENCY_FIELD
    is_outcome: bool