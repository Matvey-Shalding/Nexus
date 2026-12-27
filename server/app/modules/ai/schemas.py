from enum import StrEnum
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field


class ConnectAIProviderRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    api_key: str | None = None
    base_url: str | None = None
    default_model: str | None = None


class UserProviderResponse(BaseModel):
    id: int
    base_url: str | None
    model: str | None
    key_hint: str | None


class ProviderConfig(BaseModel):
    base_url: str | None = None
    model: str | None = None
    api_key: str | None = None


class UserProviderConfig(BaseModel):
    base_url: str | None = None
    model: str | None = None
    encrypted_api_key: str | None = None
    slug: str


class GetAIProvidersResponse(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str

    id: int

    description: str

    icon_path: str

    user_providers: list[UserProviderResponse]

    requires_api_key: bool
    requires_base_url: bool
    requires_model_name: bool


class ProviderResponseError(StrEnum):
    INVALID_CREDENTIALS = "invalid_credentials"
    RATE_LIMITED = "rate_limited"
    TIMEOUT = "timeout"
    ENDPOINT_UNREACHABLE = "endpoint_unreachable"
    UPSTREAM_ERROR = "upstream_error"


provider_error_messages: dict[ProviderResponseError, str] = {
    ProviderResponseError.ENDPOINT_UNREACHABLE: "Endpoint is unreachable. Try again",
    ProviderResponseError.INVALID_CREDENTIALS: "Your credentials are invalid",
    ProviderResponseError.RATE_LIMITED: "You're out of limits",
    ProviderResponseError.TIMEOUT: "Your request has timed out. Try again",
    ProviderResponseError.UPSTREAM_ERROR: "Something went wrong. Try again",
}


class TestConnectionResponse(BaseModel):
    is_success: bool
    latency_milliseconds: Annotated[int, Field(ge=0)]
    error: ProviderResponseError | None = None
    error_message: str | None = None
