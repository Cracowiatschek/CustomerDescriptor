from pydantic import BaseModel, Field
from typing import Annotated, Literal, Optional
from model.field_country import COUNTRY, COUNTRY_FIELD

class Address(BaseModel):
    city: Optional[Annotated[str, Field(min_length=1, max_length=200)]]
    country: COUNTRY = COUNTRY_FIELD
    city_size: Optional[Annotated[int, Field(ge=100, le=100_000_000)]]
    state: str
    postal_code: Optional[Annotated[str, Field(pattern=r'\d\d-\d\d\d|\d\d\d\d\d')]]
