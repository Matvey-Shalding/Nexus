import secrets
from typing import Annotated

from fastapi import Depends, Header

from app.config import settings
from app.deps import db_dependency
from app.error import InvalidBotId, TelegramAccountNotFound, UnauthorizedError
from services.telegram.account import TelegramAccount, TelegramAccountRepository


def verify_bot(bot_id: Annotated[str, Header()]):
    if not secrets.compare_digest(settings.TELEGRAM_BOT_ID, bot_id):
        raise InvalidBotId()


bot_dependency = Depends(verify_bot)


async def get_current_user(
    db: db_dependency, user_id: Annotated[str, Header()]
) -> TelegramAccount:
    try:
        telegram_user_id = int(user_id)
    except ValueError as exc:
        raise UnauthorizedError("Invalid Telegram user id.") from exc

    telegram_account = await TelegramAccountRepository().get_by_telegram_user_id(
        db, telegram_user_id
    )

    if not telegram_account:
        raise TelegramAccountNotFound()

    return telegram_account


telegram_user_dependency = Annotated[TelegramAccount, Depends(get_current_user)]
