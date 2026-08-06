from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.database import get_db, create_tables
from app.api.auth import router as auth_router
from app.api.notifications import router as notifications_router
from app.api.webhooks import router as webhooks_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tables()
    async for db in get_db():
        from app.repositories.user_repository import UserRepository
        await UserRepository(db).seed()
        break
    yield

app = FastAPI(title=settings.PROJECT_NAME, version=settings.VERSION,
              openapi_url=f"{settings.API_V1_STR}/openapi.json", lifespan=lifespan)

app.add_middleware(CORSMiddleware,
                   allow_origins=["*"],
                   allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

app.include_router(auth_router, prefix=settings.API_V1_STR)
app.include_router(notifications_router, prefix=settings.API_V1_STR)
app.include_router(webhooks_router, prefix=settings.API_V1_STR)

@app.get("/health")
async def health():
    return {"status": "ok", "environment": settings.ENVIRONMENT}
