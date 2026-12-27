from app.modules.auth.dependencies import user_dependency
from app.modules.telegram.dependencies import (
    link_service_dependency,
    telegram_account_service_dependency,
)
from app.modules.telegram.schemas import GetAccountResponse, LinkResponse
from fastapi import APIRouter
from starlette import status

telegram_router = APIRouter(prefix="/telegram", tags=["telegram"])


@telegram_router.get(
    "/link", status_code=status.HTTP_200_OK, response_model=LinkResponse
)
async def get_bot_link(
    user: user_dependency,
    link_service: link_service_dependency,
) -> LinkResponse:
    link = await link_service.get(user=user)
    return LinkResponse(link=link)


@telegram_router.get(
    "/account", status_code=status.HTTP_200_OK, response_model=GetAccountResponse | None
)
async def get_account(
    current_user: user_dependency,
    telegram_account_service: telegram_account_service_dependency,
):
    return await telegram_account_service.get_by_user_id(current_user)


@telegram_router.delete("/account", status_code=status.HTTP_200_OK)
async def delete_account(
    current_user: user_dependency,
    telegram_account_service: telegram_account_service_dependency,
):
    return await telegram_account_service.delete_by_user_id(current_user)
