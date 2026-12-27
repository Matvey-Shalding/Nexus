from app.modules.users.models import User
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


class UserRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def get_user_by_email(self, email: str) -> User | None:
        result = await self.db.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()

    async def get_user_by_id(self, id: int) -> User | None:
        return await self.db.get(User, id)

    def add_user(self, user_model: User) -> User:
        self.db.add(user_model)
        return user_model

    def update_user(self, data: dict, current_user: User) -> User:
        for key, value in data.items():
            setattr(current_user, key, value)

        return current_user
