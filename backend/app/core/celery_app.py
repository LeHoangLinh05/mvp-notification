from celery import Celery
from app.core.config import settings

celery_app = Celery("notifications", broker=settings.CELERY_BROKER_URL)
celery_app.conf.result_backend = settings.REDIS_URL
