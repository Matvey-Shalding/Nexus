from fastapi import APIRouter
from starlette import status

from app.deps import db_dependency
from app.schemas.telegram_account import (
    Account,
    AccountExistsResponse,
    ConnectAccountRequest,
    ProfileForTelegram,
)
from dependencies.bot import bot_dependency, telegram_user_dependency
from repositories.user import UserRepository
from services.telegram.account import TelegramAccountService
from services.user import UserService

bot_router = APIRouter(prefix="bot", tags=["bot"], dependencies=[bot_dependency])

telegram_account_service = TelegramAccountService()


@bot_router.post("/account", status_code=status.HTTP_200_OK)
async def connect_account(
    db: db_dependency,
    connect_account_request: ConnectAccountRequest,
):

    await telegram_account_service.connect(
        connect_account_request=connect_account_request, db=db
    )


@bot_router.get(
    "/account",
    status_code=status.HTTP_200_OK,
    response_model=Account | None,
)
async def get_telegram_account_by_telegram_user_id(
    account: telegram_user_dependency,
) -> AccountExistsResponse:
    return AccountExistsResponse(is_connected=bool(account))


@bot_router.delete("/account", status_code=status.HTTP_200_OK)
async def delete_account_by_telegram_id(
    db: db_dependency, account: telegram_user_dependency
):
    await telegram_account_service.delete_by_telegram_id(db, account.telegram_user_id)


@bot_router.get(
    "/profile", status_code=status.HTTP_200_OK, response_model=ProfileForTelegram
)
async def get_user_profile(db: db_dependency, account: telegram_user_dependency):
    await UserService().get_user_profile_by_telegram_account(db, account)
