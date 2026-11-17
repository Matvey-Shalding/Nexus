from datetime import UTC, datetime, timedelta

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.telegram_link import TelegramLink


class LinkRepository:
    async def create(self, db: AsyncSession, user_id: int, hashed_token: str):

        expires_at: datetime = datetime.now(UTC) + timedelta(minutes=15)

        link_model = TelegramLink(
            user_id=user_id, token_hash=hashed_token, expires_at=expires_at
        )

        db.add(link_model)

    async def get(self, db: AsyncSession, hashed_link: str) -> TelegramLink | None:
        res = await db.execute(
            select(TelegramLink).where(TelegramLink.token_hash == hashed_link)
        )

        return res.scalar_one_or_none()
