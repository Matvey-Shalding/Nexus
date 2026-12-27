from app.deps import db_dependency
from app.schemas.settings import GetAISettingsResponse, UpdateSettingsRequest
from dependencies.user import user_dependency
from fastapi import APIRouter, status
from services.settings import SettingsService

settings_router = APIRouter(prefix="/settings", tags=["settings"])

settings_service = SettingsService()


@settings_router.get(
    "/ai", status_code=status.HTTP_200_OK, response_model=GetAISettingsResponse
)
async def get_ai_settings(user: user_dependency, db: db_dependency):
    return await settings_service.get_ai_settings(user, db)


@settings_router.patch("/", status_code=status.HTTP_200_OK)
async def update_settings(
    request: UpdateSettingsRequest, user: user_dependency, db: db_dependency
):
    await settings_service.update_settings(user, db, request)
