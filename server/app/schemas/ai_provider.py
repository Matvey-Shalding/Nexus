from pydantic import BaseModel, ConfigDict


class ConnectAIProviderRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    api_key: str | None = None
    bade_url: str | None = None
    default_model: str | None = None


class UserProviderResponse(BaseModel):
    encrypted_api_key: str | None
    base_url: str | None
    model: str | None
    key_hint: str | None


class GetAIProvidersResponse(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str

    slug: str

    description: str

    icon_path: str

    user_providers: list[UserProviderResponse]

    requires_api_key: bool
    requires_base_url: bool
    requires_model_name: bool
