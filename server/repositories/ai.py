from app.models import AI_Provider, UserProvider
from sqlalchemy import delete, select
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

    async def get_provider(
        self, db: AsyncSession, provider_id: int
    ) -> AI_Provider | None:
        return (
            await db.execute(select(AI_Provider).where(AI_Provider.id == provider_id))
        ).scalar_one_or_none()

    def add_provider(self, db: AsyncSession, provider: UserProvider) -> None:
        db.add(provider)

    async def delete_provider(
        self, db: AsyncSession, user_id: int, provider_id: int
    ) -> None:
        await db.execute(
            delete(UserProvider).where(
                UserProvider.user_id == user_id, UserProvider.provider_id == provider_id
            )
        )
