"""Marketing agreement model definition."""
from pydantic import BaseModel, Field

class MarketingAgreement(BaseModel):
    """Marketing agreement data model."""
    is_agreed: bool = Field(alias="isAgreed", description="Whether the customer agreed or unagreed")
    is_agreed_email: bool
    is_agreed_sms: bool
    is_agreed_push: bool
    is_agreed_phone: bool