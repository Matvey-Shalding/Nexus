import secrets
from typing import Annotated

from app.core.config import settings
from app.core.error import InvalidBotId, TelegramAccountNotFound, UnauthorizedError
from app.modules.telegram.dependencies import telegram_account_service_dependency
from app.modules.telegram.models import TelegramAccount
from fastapi import Depends, Header


def verify_bot(bot_id: Annotated[str, Header()]):
    if not secrets.compare_digest(settings.TELEGRAM_BOT_ID, bot_id):
        raise InvalidBotId()


bot_dependency = Depends(verify_bot)


async def get_current_user(
    telegram_account_service: telegram_account_service_dependency,
    user_id: Annotated[str, Header()],
) -> TelegramAccount:
    try:
        telegram_user_id = int(user_id)
    except ValueError as exc:
        raise UnauthorizedError("Invalid Telegram user id.") from exc

    telegram_account = await telegram_account_service.get_by_telegram_user_id(
        telegram_user_id
    )

    if not telegram_account:
        raise TelegramAccountNotFound()

    return telegram_account


telegram_user_dependency = Annotated[TelegramAccount, Depends(get_current_user)]
