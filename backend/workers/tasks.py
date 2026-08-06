from app.core.celery_app import celery_app

@celery_app.task
def send_task(notification_id: int, recipient: str, message: str, channel: str):
    """Gửi notification qua channel tương ứng."""
    print(f"[{channel.upper()}] → {recipient}: {message[:50]}")
