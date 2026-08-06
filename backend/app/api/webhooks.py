import logging
import httpx
from fastapi import APIRouter, Depends
from app.schemas.notification import WebhookTest
from app.api.deps import get_current_user
from app.models.notification import User

router = APIRouter(prefix="/webhooks", tags=["Webhooks"])
logger = logging.getLogger("webhook_api")

@router.post("/test")
async def test_webhook(data: WebhookTest, _: User = Depends(get_current_user)):
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            resp = await client.post(data.webhook_url, json=data.payload or {})
        return {"status": resp.status_code, "response": resp.text[:300]}
    except Exception as e:
        return {"error": str(e)}
