from fastapi import APIRouter
from starlette import status

from app.deps import db_dependency
from app.schemas.telegram_account import (
    Account,
    AccountExistsResponse,
    ConfirmLinkRequest,
    ConfirmLinkResponse,
    ConnectAccountRequest,
)
from app.schemas.user import UserProfile
from dependencies.bot import bot_dependency, telegram_user_dependency
from services.telegram.account import TelegramAccountService
from services.user import UserService

bot_router = APIRouter(prefix="/bot", tags=["bot"], dependencies=[bot_dependency])

telegram_account_service = TelegramAccountService()


@bot_router.post(
    "/link", status_code=status.HTTP_200_OK, response_model=ConfirmLinkResponse
)
async def confirm_link(db: db_dependency, confirm_link_request: ConfirmLinkRequest):
    res = await telegram_account_service.confirm_link(
        db, confirm_link_request.link, confirm_link_request.telegram_user_id
    )

    return ConfirmLinkResponse(email=res)


@bot_router.post("/account", status_code=status.HTTP_200_OK)
async def connect_account(
    db: db_dependency,
    connect_account_request: ConnectAccountRequest,
):
    print(connect_account_request)
    await telegram_account_service.connect(
        connect_account_request=connect_account_request, db=db
    )


@bot_router.get(
    "/account/{telegram_user_id}",
    status_code=status.HTTP_200_OK,
    response_model=AccountExistsResponse,
)
async def get_telegram_account_by_telegram_user_id(
    db: db_dependency, telegram_user_id: int
) -> AccountExistsResponse:
    return AccountExistsResponse(
        is_connected=bool(
            await TelegramAccountService().get_by_telegram_user_id(db, telegram_user_id)
        )
    )


@bot_router.delete("/account", status_code=status.HTTP_200_OK)
async def delete_account_by_telegram_id(
    db: db_dependency, account: telegram_user_dependency
):
    await telegram_account_service.delete_by_telegram_id(db, account.telegram_user_id)


@bot_router.get("/profile", status_code=status.HTTP_200_OK, response_model=UserProfile)
async def get_user_profile(db: db_dependency, account: telegram_user_dependency):
    return await UserService().get_user_profile_by_telegram_account(db, account)
