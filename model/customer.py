from pydantic import BaseModel
from typing import List
from model.address import Address
from model.contact_details import ContactDetails
from model.marketing_agreement import MarketingAgreement
from model.products import Product
from model.activity import Activity


class Customer(BaseModel):
    customer_id: int
    age: int
    sex: str
    address: Address
    marketing_agreement: MarketingAgreement
    contact_details: ContactDetails
    products: List[Product]
    activity: Activity

json_data = Customer.model_json_schema()
print(json_data)

