from pydantic import BaseModel


class UpdateSettingsRequest(BaseModel):
    ai_enabled: bool | None = None
    default_user_provider_id: int | None = None


class GetAISettingsResponse(BaseModel):
    ai_enabled: bool
    default_user_provider_id: int | None
