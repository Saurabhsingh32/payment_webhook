from datetime import datetime

from pydantic import BaseModel, ConfigDict


class WebhookResponse(BaseModel):
    message: str


class PaymentEventResponse(BaseModel):
    event_type: str
    received_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )