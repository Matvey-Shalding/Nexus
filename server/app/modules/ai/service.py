from collections.abc import Callable

from app.core.encrypt.encrypt import EncryptService
from app.core.error import (
    InvalidConnectProviderRequest,
    InvalidProviderId,
)
from app.modules.ai.adapters.ai_adapter import AIAdapter
from app.modules.ai.adapters.factory import get_adapter_by_slug
from app.modules.ai.models import UserProvider
from app.modules.ai.repository import AIRepository
from app.modules.ai.schemas import (
    ConnectAIProviderRequest,
    ProviderConfig,
    TestConnectionResponse,
)
from app.modules.settings.repository import SettingsRepository
from app.modules.users.models import User
from httpx2 import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession


class AIService:
    ai_repository: AIRepository

    settings_repository: SettingsRepository

    encrypt_service: EncryptService

    httpx_client: AsyncClient

    db: AsyncSession

    adapter_resolver: Callable[[str], type[AIAdapter] | None]

    def __init__(
        self,
        ai_repository: AIRepository,
        settings_repository: SettingsRepository,
        encrypt_service: EncryptService,
        httpx_client: AsyncClient,
        db: AsyncSession,
        adapter_resolver: Callable[[str], type[AIAdapter] | None] = get_adapter_by_slug,
    ) -> None:
        self.ai_repository = ai_repository
        self.settings_repository = settings_repository
        self.encrypt_service = encrypt_service
        self.httpx_client = httpx_client
        self.db = db
        self.adapter_resolver = adapter_resolver

    async def get_providers(self, user: User):
        return await self.ai_repository.get_providers(user.id)

    async def disconnect_provider(self, user: User, provider_id: int):
        await self.ai_repository.delete_provider(user.id, provider_id)

        await self.db.flush()

        settings = await self.settings_repository.get_by_id(user.id)

        if not settings.default_user_provider_id:
            providers = await self.ai_repository.get_providers(user.id)

            for provider in providers:
                if len(provider.user_providers):
                    settings.default_user_provider = provider.user_providers[0]
                    break

        await self.db.commit()

    async def test_connection(
        self, user: User, provider_id: int
    ) -> TestConnectionResponse:
        user_provider_config = await self.ai_repository.get_user_provider_config(
            user.id, provider_id
        )

        if user_provider_config is None:
            raise InvalidProviderId()

        adapter: type[AIAdapter] | None = self.adapter_resolver(
            user_provider_config.slug
        )

        if not adapter:
            raise InvalidProviderId()

        decrypted_api_key: str | None = (
            None
            if not user_provider_config.encrypted_api_key
            else self.encrypt_service.decrypt(user_provider_config.encrypted_api_key)
        )

        config: ProviderConfig = ProviderConfig(
            base_url=user_provider_config.base_url,
            model=user_provider_config.model,
            api_key=decrypted_api_key,
        )

        return await adapter(config, self.httpx_client).test_connection()

    async def connect_provider(
        self,
        user: User,
        connect_provider_request: ConnectAIProviderRequest,
        provider_id: int,
    ):
        ai_provider = await self.ai_repository.get_ai_provider(provider_id)

        if ai_provider is None:
            raise InvalidProviderId()

        request = connect_provider_request.model_dump(exclude_unset=True)

        if ai_provider.requires_api_key and not request.get("api_key"):
            raise InvalidConnectProviderRequest()

        if ai_provider.requires_base_url and not request.get("base_url"):
            raise InvalidConnectProviderRequest()

        if ai_provider.requires_model_name and not request.get("default_model"):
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

        self.ai_repository.add_provider(user_provider)

        settings = await self.settings_repository.get_by_id(user.id)

        if not settings.default_user_provider_id:
            settings.default_user_provider = user_provider

        await self.db.commit()
