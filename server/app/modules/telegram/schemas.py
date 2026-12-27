from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

telegram_username = Annotated[str, Field(min_length=2, max_length=50)]


class LinkResponse(BaseModel):
    link: str


class ConfirmLinkRequest(BaseModel):
    telegram_user_id: int
    link: str


class ConfirmLinkResponse(BaseModel):
    email: str


class ConnectAccountRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    telegram_user_id: int
    link: str
    telegram_username: telegram_username


class GetAccountResponse(BaseModel):
    telegram_username: telegram_username


class AccountExistsResponse(BaseModel):
    is_connected: bool
