from pydantic import BaseModel

class ContactDetails(BaseModel):
    is_valid_phone_number: bool
    is_valid_email: bool
    is_valid_mobile_app: bool