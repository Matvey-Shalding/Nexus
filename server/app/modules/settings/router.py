from app.modules.auth.dependencies import user_dependency
from app.modules.settings.dependencies import settings_service_dependency
from app.modules.settings.schemas import GetAISettingsResponse, UpdateSettingsRequest
from fastapi import APIRouter, status

settings_router = APIRouter(prefix="/settings", tags=["settings"])


@settings_router.get(
    "/ai", status_code=status.HTTP_200_OK, response_model=GetAISettingsResponse
)
async def get_ai_settings(
    user: user_dependency,
    settings_service: settings_service_dependency,
):
    return await settings_service.get_ai_settings(user)


@settings_router.patch("/", status_code=status.HTTP_200_OK)
async def update_settings(
    request: UpdateSettingsRequest,
    user: user_dependency,
    settings_service: settings_service_dependency,
):
    await settings_service.update_settings(user, request)
