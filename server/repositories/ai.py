from app.models import AI_Provider, UserProvider
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload


class AIRepository:
    async def get_providers(self, db: AsyncSession, user_id: int):
        stmt = select(AI_Provider).options(
            selectinload(
                AI_Provider.user_providers.and_(UserProvider.user_id == user_id)
            )
        )

        res = (await db.execute(stmt)).scalars().all()

        return res

    async def get_provider(self, db: AsyncSession, slug: str) -> AI_Provider | None:
        return (
            await db.execute(select(AI_Provider).where(AI_Provider.slug == slug))
        ).scalar_one_or_none()

    async def add_provider(self, db: AsyncSession, provider: UserProvider) -> None:
        db.add(provider)
