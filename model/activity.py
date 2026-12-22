"""Activity model definition."""
from datetime import datetime
from decimal import Decimal
from typing import Literal
from pydantic import BaseModel, Field

class ActivityDetails(BaseModel):
    """Activity details data model."""
    description: str = Field(alias="description",
                             description="Activity description eg. system, product etc.")
    additional_description: str = Field(alias="additional_description",
                                        description="Activity additional description eg. complaint id, application id")
    value: Decimal = Field(alias="value", description="Activity value eg. asking loan balance net")
    additional_value: Decimal = Field(alias="additional_value",
                                      description="Activity additional value eg. asking loan balance gross" )

class Activity(BaseModel):
    """Activity data model."""
    type: Literal["login", "complaint", "application"] = Field(alias="type", description="Activity type",
                                                               examples=["login", "complaint", "application"])
    timestamp: datetime = Field(alias="timestamp", description="Activity timestamp")
    status: Literal["start", "error", "success"] = Field(alias="status", description="Status of the activity",
                                                         examples=["start", "error", "success"])
    details: ActivityDetails = Field(alias="details", description="Activity details")