from fastapi import APIRouter, Depends, Request, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.schemas.notification import NotificationCreate, NotificationResponse, OtpRequest
from app.services.notification_service import NotificationService
from app.api.deps import get_current_user
from app.models.notification import User

router = APIRouter(prefix="/notifications", tags=["Notifications"])

@router.get("/", response_model=list[NotificationResponse])
async def list_notifications(db: AsyncSession = Depends(get_db),
                              _: User = Depends(get_current_user)):
    return await NotificationService(db).list_notifications()

@router.post("/send", response_model=NotificationResponse, status_code=status.HTTP_202_ACCEPTED)
async def send_notification(data: NotificationCreate, db: AsyncSession = Depends(get_db),
                            _: User = Depends(get_current_user)):
    return await NotificationService(db).send_notification(data)

@router.post("/otp/send")
async def send_otp(data: OtpRequest, db: AsyncSession = Depends(get_db)):
    return await NotificationService(db).send_otp(data.phone)

@router.post("/import")
async def import_config(request: Request, db: AsyncSession = Depends(get_db),
                        _: User = Depends(get_current_user)):
    raw = await request.body()
    return await NotificationService(db).import_config(raw)
