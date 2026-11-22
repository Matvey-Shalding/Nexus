from typing import TypedDict


class ConfirmLinkResponse(TypedDict):
    email: str


class GetAccountResponse(TypedDict):
    is_connected: bool
