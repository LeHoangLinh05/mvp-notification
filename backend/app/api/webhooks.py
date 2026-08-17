import logging
import httpx
import ipaddress
from urllib.parse import urlparse
from fastapi import APIRouter, Depends, HTTPException
from app.schemas.notification import WebhookTest
from app.api.deps import get_current_user
from app.models.notification import User

router = APIRouter(prefix="/webhooks", tags=["Webhooks"])
logger = logging.getLogger("webhook_api")

def validate_webhook_url(url: str):
    try:
        parsed = urlparse(url)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid URL format")
    
    if parsed.scheme not in ("http", "https"):
        raise HTTPException(status_code=400, detail="Only http and https schemes are allowed")
    
    hostname = parsed.hostname
    if not hostname:
        raise HTTPException(status_code=400, detail="Invalid URL: missing hostname")
    
    if hostname.lower() in ("localhost", "169.254.169.254"):
        raise HTTPException(status_code=400, detail="URL points to a blocked address")
        
    try:
        ip = ipaddress.ip_address(hostname)
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved:
            raise HTTPException(status_code=400, detail="URL points to a blocked IP address")
    except ValueError:
        pass

@router.post("/test")
async def test_webhook(data: WebhookTest, _: User = Depends(get_current_user)):
    validate_webhook_url(data.webhook_url)
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            resp = await client.post(data.webhook_url, json=data.payload or {})
        return {"status": resp.status_code, "response": resp.text[:300]}
    except Exception as e:
        return {"error": str(e)}
