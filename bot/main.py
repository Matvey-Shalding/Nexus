import asyncio
import logging

import httpx
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import ExceptionTypeFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import BotCommand, ErrorEvent, Message

from api.client import APIClient
from api.errors import is_unauthenticated_error
from config.cache import cache
from config.messages import MESSAGES
from config.settings import config
from handlers import root_router
from keyboards.reply_kb import not_connected_kb

logger = logging.getLogger(__name__)
dp = Dispatcher()


async def raise_on_4xx_5xx(response: httpx.Response) -> None:

    if response.is_error:
        await response.aread()
    response.raise_for_status()


@dp.startup()
async def on_startup(dispatcher: Dispatcher, bot: Bot) -> None:
    client = httpx.AsyncClient(
        headers={"bot-id": config.BOT_ID},
        base_url=f"{config.API_URL}/bot/",
        timeout=10.0,
        event_hooks={"response": [raise_on_4xx_5xx]},
    )
    dispatcher["http_client"] = client
    dispatcher["api"] = APIClient(client)

    await bot.set_my_commands(
        [
            BotCommand(command="start", description="Start or check connection"),
            BotCommand(command="today", description="View today's tasks"),
            BotCommand(command="all", description="View all open tasks"),
            BotCommand(command="new", description="Create a new task"),
            BotCommand(command="settings", description="Account settings"),
            BotCommand(command="cancel", description="Cancel current action"),
        ]
    )


@dp.shutdown()
async def on_shutdown(dispatcher: Dispatcher) -> None:
    client: httpx.AsyncClient | None = dispatcher.get("http_client")
    if client is not None:
        await client.aclose()


@dp.error(ExceptionTypeFilter(httpx.HTTPStatusError))
async def handle_httpx_error(
    event: ErrorEvent, state: FSMContext | None = None
) -> None:
    exc = event.exception
    if not isinstance(exc, httpx.HTTPStatusError):
        return

    if not is_unauthenticated_error(exc):
        logger.warning(
            "Unhandled HTTPStatusError %s for update %s",
            exc.response.status_code,
            event.update.update_id,
        )
        return

    if state is not None:
        await state.clear()

    if event.update.message:
        if event.update.message.from_user:
            cache.invalidate(event.update.message.from_user.id)
        await event.update.message.answer(
            MESSAGES.SESSION_EXPIRED,
            reply_markup=not_connected_kb,
        )
    elif event.update.callback_query:
        callback = event.update.callback_query
        if callback.from_user:
            cache.invalidate(callback.from_user.id)
        try:
            await callback.answer(MESSAGES.NOT_CONNECTED_TOAST)
        except TelegramBadRequest:
            pass
        if isinstance(callback.message, Message):
            await callback.message.answer(
                MESSAGES.SESSION_EXPIRED,
                reply_markup=not_connected_kb,
            )


async def main() -> None:
    bot = Bot(
        config.BOT_API_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

    dp.include_router(root_router)

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Bot was stopped")
