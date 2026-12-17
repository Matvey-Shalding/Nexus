from app.deps import db_dependency
from app.schemas.link import LinkResponse
from app.schemas.telegram_account import GetAccountResponse
from fastapi import APIRouter
from services.telegram.account import TelegramAccountService
from services.telegram.link import LinkService
from starlette import status

from .users import user_dependency

telegram_router = APIRouter(prefix="/telegram", tags=["telegram"])

link_service = LinkService()

telegram_account_service = TelegramAccountService()


@telegram_router.get(
    "/link", status_code=status.HTTP_200_OK, response_model=LinkResponse
)
async def get_bot_link(user: user_dependency, db: db_dependency) -> LinkResponse:
    link = await link_service.get(user=user, db=db)
    return LinkResponse(link=link)


@telegram_router.get(
    "/account", status_code=status.HTTP_200_OK, response_model=GetAccountResponse | None
)
async def get_account(db: db_dependency, current_user: user_dependency):
    return await telegram_account_service.get_by_user_id(db, current_user)


@telegram_router.delete("/account", status_code=status.HTTP_200_OK)
async def delete_account(db: db_dependency, current_user: user_dependency):
    return await telegram_account_service.delete_by_user_id(db, current_user)
