from app.modules.ai.models import AI_Provider, UserProvider
from app.modules.ai.schemas import UserProviderConfig
from sqlalchemy import delete, exists, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload


class AIRepository:
    db: AsyncSession

    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def get_providers(self, user_id: int):
        stmt = select(AI_Provider).options(
            selectinload(
                AI_Provider.user_providers.and_(UserProvider.user_id == user_id)
            )
        )

        res = (await self.db.execute(stmt)).scalars().all()

        return res

    async def get_ai_provider(self, provider_id: int) -> AI_Provider | None:
        return (
            await self.db.execute(
                select(AI_Provider).where(AI_Provider.id == provider_id)
            )
        ).scalar_one_or_none()

    async def get_user_provider(self, user_id: int, provider_id: int) -> bool:
        return (
            await self.db.execute(
                select(
                    exists().where(
                        UserProvider.user_id == user_id, UserProvider.id == provider_id
                    )
                )
            )
        ).scalar_one()

    async def get_user_provider_config(
        self, user_id: int, provider_id: int
    ) -> UserProviderConfig | None:
        stmt = (
            select(
                AI_Provider.slug,
                AI_Provider.default_model,
                UserProvider.encrypted_api_key,
                UserProvider.base_url,
                UserProvider.model,
            )
            .join(UserProvider.provider)
            .where(
                UserProvider.id == provider_id,
                UserProvider.user_id == user_id,
            )
        )

        result = await self.db.execute(stmt)
        row = result.mappings().first()  # Use .mappings() for column selections

        if not row:
            return None

        return UserProviderConfig(
            slug=row["slug"],
            model=row["model"] or row["default_model"],  # Clean fallback
            encrypted_api_key=row["encrypted_api_key"],
            base_url=row["base_url"],
        )

    def add_provider(self, provider: UserProvider) -> None:
        self.db.add(provider)

    async def delete_provider(self, user_id: int, provider_id: int) -> None:
        await self.db.execute(
            delete(UserProvider).where(
                UserProvider.user_id == user_id, UserProvider.provider_id == provider_id
            )
        )
