from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field

class Analytics(BaseModel):
    model_name: str = Field(alias="model_name", description="Model name")
    score: Decimal = Field(alias="score", description="Score")
    model_goal: str = Field(alias="model_goal", description="Model goal")
    scoring_date: datetime = Field(alias="scoring_date", description="Scoring date")