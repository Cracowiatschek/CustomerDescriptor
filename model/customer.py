"""Customer model definition."""
from pydantic import BaseModel, Field
from typing import List, Annotated, Literal, Optional
from .address import Address
from .analytics import Analytics
from .contact_details import ContactDetails
from .marketing_agreement import MarketingAgreement
from .products import Product
from .activity import Activity


class Customer(BaseModel):
    """Customer data model."""
    customer_id: Annotated[int, Field(ge=1)] = Field(alias="id", description="Customer ID")
    age: Annotated[int, Field(ge=1, le=150)] = Field(alias="age", description="Customer age")
    sex: Literal["male", "female"] = Field(alias="sex", description="Customer biological sex")
    address: Address = Field(alias="address", description="Customer address")
    marketing_agreement: MarketingAgreement = Field(alias="marketing_agreement", description="Customer marketing agreement flags")
    contact_details: ContactDetails = Field(alias="contact_details", description="Customer contact details")
    products: Optional[List[Product]] = Field(alias="products", description="Customer products")
    activities: Optional[List[Activity]] = Field(alias="activities", description="Customer activities eg. send application, logins, complaints")
    analytics: Optional[List[Analytics]] = Field(alias="analytics", description="Customer analytics")

