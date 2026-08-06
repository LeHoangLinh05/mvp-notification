import logging
from datetime import datetime, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.notification import Notification, OTPRecord
from app.schemas.notification import NotificationCreate

logger = logging.getLogger("notification_repo")


class NotificationRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> list[Notification]:
        result = await self.db.execute(select(Notification).order_by(Notification.created_at.desc()))
        return list(result.scalars().all())

    async def get_by_idempotency_key(self, key: str) -> Notification | None:
        result = await self.db.execute(
            select(Notification).where(Notification.idempotency_key == key))
        return result.scalar_one_or_none()

    async def create(self, data: NotificationCreate) -> Notification:
        logger.info(f"Notification queued for: {data.recipient}")

        notif = Notification(recipient=data.recipient, message=data.message,
                             channel=data.channel, idempotency_key=data.idempotency_key)
        self.db.add(notif); await self.db.commit(); await self.db.refresh(notif)
        return notif

    async def mark_sent(self, notif: Notification):
        notif.status = "sent"; notif.sent_at = datetime.utcnow()
        await self.db.commit()


class OTPRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_otp(self, phone: str, otp_code: str) -> OTPRecord:
        record = OTPRecord(phone=phone, otp_code=otp_code,
                           expires_at=datetime.utcnow() + timedelta(minutes=5))
        self.db.add(record); await self.db.commit(); await self.db.refresh(record)
        return record
