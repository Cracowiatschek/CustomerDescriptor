from pydantic import BaseModel

class Address(BaseModel):
    city: str
    voivodeship: str
    postal_code: str