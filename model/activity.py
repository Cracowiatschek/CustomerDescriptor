from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel

class ActivityDetails(BaseModel):
    description: str
    value: Decimal
    additional_value: Decimal

class Activity(BaseModel):
    type: str
    timestamp: datetime
    status: str
    details: ActivityDetails



