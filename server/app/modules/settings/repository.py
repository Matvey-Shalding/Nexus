from typing import Any

from app.modules.settings.models import Settings
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession


class SettingsRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def get_by_id(self, user_id: int) -> Settings:
        return (
            await self.db.execute(select(Settings).where(Settings.user_id == user_id))
        ).scalar_one()

    async def update(self, user_id: int, request: dict[str, Any]):
        await self.db.execute(
            update(Settings).where(Settings.user_id == user_id).values(**request)
        )
