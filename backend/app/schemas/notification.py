from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class NotificationCreate(BaseModel):
    recipient: str
    message: str
    channel: str = "email"
    idempotency_key: Optional[str] = None

class NotificationResponse(BaseModel):
    id: int; recipient: str; message: str; channel: str; status: str
    created_at: datetime
    model_config = {"from_attributes": True}

class WebhookTest(BaseModel):
    webhook_url: str
    payload: Optional[dict] = None

class OtpRequest(BaseModel):
    phone: str
