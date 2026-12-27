from app.modules.ai.dependencies import ai_service_dependency
from app.modules.ai.schemas import (
    ConnectAIProviderRequest,
    GetAIProvidersResponse,
    TestConnectionResponse,
)
from app.modules.auth.dependencies import user_dependency
from fastapi import APIRouter
from starlette import status

ai_router = APIRouter(prefix="/ai", tags=["ai"])


@ai_router.get(
    "/providers",
    status_code=status.HTTP_200_OK,
    response_model=list[GetAIProvidersResponse],
)
async def get_providers(
    current_user: user_dependency, ai_service: ai_service_dependency
):
    return await ai_service.get_providers(current_user)


@ai_router.post("/providers/{provider_id}", status_code=status.HTTP_201_CREATED)
async def connect_provider(
    current_user: user_dependency,
    connect_provider_request: ConnectAIProviderRequest,
    provider_id: int,
    ai_service: ai_service_dependency,
):
    await ai_service.connect_provider(
        current_user, connect_provider_request, provider_id
    )


@ai_router.delete("/providers/{provider_id}", status_code=status.HTTP_200_OK)
async def disconnect_provider(
    current_user: user_dependency,
    provider_id: int,
    ai_service: ai_service_dependency,
):
    await ai_service.disconnect_provider(current_user, provider_id)


@ai_router.post(
    "/providers/{provider_id}/test-connection",
    status_code=status.HTTP_200_OK,
    response_model=TestConnectionResponse,
)
async def test_provider(
    current_user: user_dependency, provider_id: int, ai_service: ai_service_dependency
):
    return await ai_service.test_connection(current_user, provider_id)
