from app.deps import db_dependency
from app.schemas.ai_provider import ConnectAIProviderRequest, GetAIProvidersResponse
from dependencies.user import user_dependency
from fastapi import APIRouter
from services.ai import AIService
from starlette import status

ai_router = APIRouter(prefix="/ai", tags=["ai"])

ai_service = AIService()


@ai_router.get(
    "/providers",
    status_code=status.HTTP_200_OK,
    response_model=list[GetAIProvidersResponse],
)
async def get_providers(db: db_dependency, current_user: user_dependency):
    return await ai_service.get_providers(db, current_user)


@ai_router.put("/providers/{provider_id}", status_code=status.HTTP_201_CREATED)
async def connect_provider(
    db: db_dependency,
    current_user: user_dependency,
    connect_provider_request: ConnectAIProviderRequest,
    provider_id: int,
):
    await ai_service.connect_provider(
        db, current_user, connect_provider_request, provider_id
    )


@ai_router.delete("/providers/{provider_id}", status_code=status.HTTP_200_OK)
async def disconnect_provider(
    db: db_dependency,
    current_user: user_dependency,
    provider_id: int,
):
    await ai_service.disconnect_provider(db, current_user, provider_id)
