from pydantic import BaseModel

class MarketingAgreement(BaseModel):
    has_web_agreement: bool
    has_mobile_agreement: bool
    has_offline_agreement: bool
    has_sms_agreement: bool
    has_email_agreement: bool
    has_marketing_objection: bool
