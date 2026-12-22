"""Contact details model definition."""
from pydantic import BaseModel, Field


class ContactDetails(BaseModel):
    """Contact details data model."""
    is_valid_phone_number: bool = Field(alias="is_valid_phone_number",
                                        description="Whether or not the phone number is valid")
    is_valid_email: bool = Field(alias="is_valid_email", description="Whether or not the email address is valid")
    is_valid_mobile_app: bool = Field(alias="is_valid_mobile_app", description="Whether or not the mobile app is valid")