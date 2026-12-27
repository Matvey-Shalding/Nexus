from typing import Any

from app.models import Settings
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession


class SettingsRepository:
    async def get_by_id(self, db: AsyncSession, user_id: int) -> Settings:
        return (
            await db.execute(select(Settings).where(Settings.user_id == user_id))
        ).scalar_one()

    async def update(self, db: AsyncSession, user_id: int, request: dict[str, Any]):
        await db.execute(
            update(Settings).where(Settings.user_id == user_id).values(**request)
        )
