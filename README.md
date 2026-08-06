# MVP Notification Service

## Stack
- Backend: FastAPI + SQLAlchemy async + SQLite + Celery (Redis optional)
- Frontend: Next.js 15 + Tailwind + Zustand

## Chạy local

### Backend
```bash
cd backend
pip install -e .
uvicorn app.main:app --reload --port 8000
# → http://localhost:8000/docs
```

### (Tùy chọn) Celery + Redis
```bash
docker run -d -p 6379:6379 redis:alpine
cd backend && celery -A workers.tasks.celery_app worker --loglevel=info
```

### Frontend
```bash
cd frontend
npm install && npm run dev
# → http://localhost:3000
```

## Tài khoản mặc định (auto-seed)
- admin@example.com / admin123

## Lỗi cố tình (7 bugs)
| # | File | Lỗi |
|---|------|-----|
| 1 | main.py | CORS Wildcard (allow_origins=["*"]) |
| 2 | api/webhooks.py | SSRF — gọi URL tùy ý từ server |
| 3 | services/notification_service.py | Pickle RCE — insecure deserialization |
| 4 | repositories/notification_repository.py | Log Injection |
| 5 | services/notification_service.py | Missing Rate Limit + OTP leak |
| 6 | workers/tasks.py | Celery task thiếu timeout/retry |
| 7 | services/notification_service.py | Race Condition — duplicate send |

> ⚠️ Repo này chứa lỗi **cố tình**. Không dùng production.
