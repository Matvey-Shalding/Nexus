from app.error import InvalidUpdateSettingsRequest
from app.models import User
from app.schemas.settings import UpdateSettingsRequest
from repositories.ai import AIRepository
from repositories.settings import SettingsRepository
from sqlalchemy.ext.asyncio import AsyncSession


class SettingsService:
    async def get_ai_settings(self, user: User, db: AsyncSession):
        return await SettingsRepository().get_by_id(db, user.id)

    async def update_settings(
        self, user: User, db: AsyncSession, request: UpdateSettingsRequest
    ):
        validated_request = request.model_dump(exclude_unset=True)

        if not validated_request:
            raise InvalidUpdateSettingsRequest()

        user_provider_id = validated_request.get("default_user_provider_id")

        if user_provider_id is not None and not AIRepository(db).get_user_provider(
            user.id, user_provider_id
        ):
            raise InvalidUpdateSettingsRequest()

        await SettingsRepository().update(db, user.id, validated_request)

        await db.commit()
