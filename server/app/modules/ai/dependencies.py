from collections.abc import Callable
from typing import Annotated

from app.core.dependencies import (
    db_dependency,
    encrypt_service_dependency,
    httpx_client_dependency,
)
from app.modules.ai.adapters.ai_adapter import AIAdapter
from app.modules.ai.adapters.factory import get_adapter_by_slug
from app.modules.ai.repository import AIRepository
from app.modules.ai.service import AIService
from app.modules.settings.dependencies import settings_repository_dependency
from fastapi import Depends


def get_ai_repository(db: db_dependency) -> AIRepository:
    return AIRepository(db)


ai_repository_dependency = Annotated[AIRepository, Depends(get_ai_repository)]


def get_adapter_resolver() -> Callable[[str], type[AIAdapter] | None]:
    return get_adapter_by_slug


adapter_resolver_dependency = Annotated[
    Callable[[str], type[AIAdapter] | None], Depends(get_adapter_resolver)
]


def get_ai_service(
    ai_repository: ai_repository_dependency,
    settings_repository: settings_repository_dependency,
    encrypt_service: encrypt_service_dependency,
    db: db_dependency,
    httpx_client: httpx_client_dependency,
    adapter_resolver: adapter_resolver_dependency,
) -> AIService:
    return AIService(
        ai_repository,
        settings_repository,
        encrypt_service,
        httpx_client,
        db,
        adapter_resolver,
    )


ai_service_dependency = Annotated[AIService, Depends(get_ai_service)]
