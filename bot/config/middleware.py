import logging
from collections.abc import Awaitable, Callable
from typing import Any

from aiogram import BaseMiddleware
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message, TelegramObject, User

from api.client import APIClient
from config.cache import cache
from config.messages import MESSAGES
from keyboards.reply_kb import not_connected_kb

logger = logging.getLogger(__name__)


async def _reply_not_connected(
    event: Message | CallbackQuery,
    text: str,
    toast: str,
) -> Any:
    if isinstance(event, CallbackQuery):
        await event.answer(toast)
        if isinstance(event.message, Message):
            return await event.message.answer(
                text=text,
                reply_markup=not_connected_kb,
            )
        return None

    return await event.answer(
        text=text,
        reply_markup=not_connected_kb,
    )


class Middleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any],
    ) -> Any:
        if not isinstance(event, (Message, CallbackQuery)):
            return await handler(event, data)

        user: User | None = data.get("event_from_user")
        if user is None:
            return await handler(event, data)

        if cache.is_connected(user.id):
            return await handler(event, data)

        api: APIClient = data["api"]

        try:
            is_connected = await api.auth.check_connection(user.id)
            if is_connected:
                cache.mark_connected(user.id)
                return await handler(event, data)

            cache.invalidate(user.id)
            state: FSMContext | None = data.get("state")
            if state is not None:
                await state.clear()

            return await _reply_not_connected(
                event,
                text=MESSAGES.NOT_CONNECTED,
                toast=MESSAGES.NOT_CONNECTED_TOAST,
            )
        except Exception:
            logger.exception(
                "Failed to verify connection status for user %s", user.id
            )
            return await _reply_not_connected(
                event,
                text=MESSAGES.CONNECTION_CHECK_ERROR,
                toast=MESSAGES.CONNECTION_CHECK_TOAST,
            )
