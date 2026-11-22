from pydantic import BaseModel


class ConfirmLinkRequest(BaseModel):
    telegram_user_id: int
    link: str


class ConfirmLinkResponse(BaseModel):
    email: str


class ConnectAccountRequest(BaseModel):
    telegram_user_id: int
    link: str
    telegram_username: str


class Account(BaseModel):
    telegram_username: str


class AccountExistsResponse(BaseModel):
    is_connected: bool
