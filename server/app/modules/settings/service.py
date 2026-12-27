from app.core.error import InvalidUpdateSettingsRequest
from app.modules.ai.repository import AIRepository
from app.modules.settings.repository import SettingsRepository
from app.modules.settings.schemas import UpdateSettingsRequest
from app.modules.users.models import User
from sqlalchemy.ext.asyncio import AsyncSession


class SettingsService:
    def __init__(
        self,
        settings_repository: SettingsRepository,
        ai_repository: AIRepository,
        db: AsyncSession,
    ) -> None:
        self.settings_repository = settings_repository
        self.ai_repository = ai_repository
        self.db = db

    async def get_ai_settings(self, user: User):
        return await self.settings_repository.get_by_id(user.id)

    async def update_settings(self, user: User, request: UpdateSettingsRequest):
        validated_request = request.model_dump(exclude_unset=True)

        if not validated_request:
            raise InvalidUpdateSettingsRequest()

        user_provider_id = validated_request.get("default_user_provider_id")

        if user_provider_id is not None and not self.ai_repository.get_user_provider(
            user.id, user_provider_id
        ):
            raise InvalidUpdateSettingsRequest()

        await self.settings_repository.update(user.id, validated_request)

        await self.db.commit()
