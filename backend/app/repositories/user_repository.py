from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.notification import User
from app.core.security import get_password_hash

class UserRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_email(self, email: str) -> User | None:
        result = await self.db.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()

    async def get_by_id(self, user_id: int) -> User | None:
        result = await self.db.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()

    async def create(self, username: str, email: str, password: str) -> User:
        user = User(username=username, email=email, hashed_password=get_password_hash(password))
        self.db.add(user); await self.db.commit(); await self.db.refresh(user)
        return user

    async def seed(self):
        if not await self.get_by_email("admin@example.com"):
            u = User(username="admin", email="admin@example.com",
                     hashed_password=get_password_hash("admin123"), role="admin")
            self.db.add(u); await self.db.commit()
