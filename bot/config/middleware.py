from collections.abc import Awaitable, Callable
from typing import Any

from aiogram import BaseMiddleware
from aiogram.types import CallbackQuery, Message, TelegramObject, User

from api.client import APIClient
from config.cache import cache
from keyboards.reply_kb import not_connected_kb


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
        print(user)
        if user is None:
            return await handler(event, data)

        api: APIClient = data["api"]

        if cache.is_connected(user.id):
            return await handler(event, data)

        try:
            is_connected = await api.auth.check_connection(user.id)
            if is_connected:
                cache.mark_connected(user.id)
                return await handler(event, data)
            else:
                return await event.answer(
                    text="Your connection is being interrupted",
                    reply_markup=not_connected_kb,
                )
        except Exception:
            return event.answer(
                text="Your connection is being interrupted",
                reply_markup=not_connected_kb,
            )
