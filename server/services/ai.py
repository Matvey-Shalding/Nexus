from app.error import (
    InvalidConnectProviderRequest,
    InvalidProviderId,
)
from app.models import User, UserProvider
from app.schemas.ai_provider import ConnectAIProviderRequest
from repositories.ai import AIRepository
from services.encrypt import EncryptService
from sqlalchemy.ext.asyncio import AsyncSession


class AIService:
    ai_repository = AIRepository()

    encrypt_service = EncryptService()

    async def get_providers(self, db: AsyncSession, user: User):
        return await self.ai_repository.get_providers(db, user.id)

    async def disconnect_provider(self, db: AsyncSession, user: User, provider_id: int):
        await self.ai_repository.delete_provider(db, user.id, provider_id)

        await db.commit()

    async def connect_provider(
        self,
        db: AsyncSession,
        user: User,
        connect_provider_request: ConnectAIProviderRequest,
        provider_id: int,
    ):
        ai_provider = await self.ai_repository.get_provider(db, provider_id)

        if ai_provider is None:
            raise InvalidProviderId()

        request = connect_provider_request.model_dump(exclude_unset=True)

        if ai_provider.requires_api_key and request.get("api_key") is None:
            raise InvalidConnectProviderRequest()

        if ai_provider.requires_base_url and request.get("base_url") is None:
            raise InvalidConnectProviderRequest()

        if ai_provider.requires_model_name and request.get("default_model") is None:
            raise InvalidConnectProviderRequest()

        key_hint = None if not request.get("api_key") else request["api_key"][-6:]

        encrypted_key = (
            None
            if not request.get("api_key")
            else self.encrypt_service.encrypt(request["api_key"])
        )

        user_provider = UserProvider(
            encrypted_api_key=encrypted_key,
            base_url=request.get("base_url"),
            model=request.get("default_model"),
            key_hint=key_hint,
            user_id=user.id,
            provider_id=provider_id,
        )

        self.ai_repository.add_provider(db, user_provider)

        await db.commit()
