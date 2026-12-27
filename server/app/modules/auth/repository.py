from app.modules.auth.models import RefreshToken
from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession


class RefreshTokenRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def get_by_token(self, hashed_token: str) -> RefreshToken | None:
        result = (
            await self.db.execute(
                select(RefreshToken).where(RefreshToken.token_hash == hashed_token)
            )
        ).scalar_one_or_none()

        return result

    async def delete_by_user_id(self, user_id: int) -> None:
        await self.db.execute(
            delete(RefreshToken).where(RefreshToken.user_id == user_id)
        )

    async def delete_by_token(self, hashed_token: str) -> None:
        await self.db.execute(
            delete(RefreshToken).where(RefreshToken.token_hash == hashed_token)
        )

    def insert(self, refresh_token: RefreshToken) -> None:
        self.db.add(refresh_token)
