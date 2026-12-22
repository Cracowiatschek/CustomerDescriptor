"""Address model definition."""
from pydantic import BaseModel, Field
from typing import Annotated, Literal, Optional
from .field_country import COUNTRY, COUNTRY_FIELD

class Address(BaseModel):
    """Address data model."""
    city: Optional[Annotated[str, Field(min_length=1, max_length=200)]] = Field(alias="city",
                                                                                description="City address")
    country: COUNTRY = COUNTRY_FIELD
    city_size: Optional[Annotated[int, Field(ge=100, le=100_000_000)]] = Field(alias="city_size",
                                                                               description="City size, if applicable")
    state: str = Field(alias="state", description="State or voivodeship address")
    postal_code: Optional[Annotated[str, Field(pattern=r'\d\d-\d\d\d|\d\d\d\d\d')]] = Field(alias="postal_code",
                                                                                            description="Postal code")