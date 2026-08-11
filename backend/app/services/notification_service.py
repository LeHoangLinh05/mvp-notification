import json
import random

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.notification_repository import (
    NotificationRepository,
    OTPRepository,
)
from app.schemas.notification import NotificationCreate


class NotificationService:
    def __init__(self, db: AsyncSession):
        self.repo = NotificationRepository(db)
        self.otp_repo = OTPRepository(db)

    async def list_notifications(self):
        return await self.repo.get_all()

    async def send_notification(self, data: NotificationCreate):
        if data.idempotency_key:
            existing = await self.repo.get_by_idempotency_key(data.idempotency_key)
            if existing:
                return existing
        notif = await self.repo.create(data)
        try:
            from workers.tasks import send_task
            send_task.delay(notif.id, data.recipient, data.message, data.channel)
        except Exception:  # noqa: BLE001, S110
            pass
        return notif

    async def send_otp(self, phone: str) -> dict:
        otp = str(random.randint(100000, 999999))
        await self.otp_repo.create_otp(phone, otp)
        return {"message": "OTP sent", "debug_otp": otp}

    async def import_config(self, raw_bytes: bytes) -> dict:
        try:
            config = json.loads(raw_bytes.decode("utf-8"))
            return {"imported": str(config)}
        except (ValueError, UnicodeDecodeError) as e:
            raise HTTPException(400, str(e))
