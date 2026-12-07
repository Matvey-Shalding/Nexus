import asyncio
import logging

import httpx
from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import ExceptionTypeFilter
from aiogram.types import ErrorEvent, Message

from config.cache import cache
from config.settings import config
from handlers import root_router
from keyboards.reply_kb import not_connected_kb

dp = Dispatcher()


@dp.error(ExceptionTypeFilter(httpx.HTTPStatusError))
async def handle_httpx_404(event: ErrorEvent):
    if not isinstance(event.exception, httpx.HTTPStatusError):
        return
    exc: httpx.HTTPStatusError = event.exception
    if exc.response.status_code == 404:
        if event.update.message:
            await event.update.message.answer(
                "You have been logged out. Try again", reply_markup=not_connected_kb
            )
            if event.update.message.from_user:
                cache.invalidate(event.update.message.from_user.id)
        elif event.update.callback_query:
            await event.update.callback_query.answer(
                "You have been logged out. Try again", reply_markup=not_connected_kb
            )
            if event.update.callback_query.from_user:
                cache.invalidate(event.update.callback_query.from_user.id)


async def main():

    bot = Bot(
        config.BOT_API_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

    dp.include_router(root_router)

    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot was stopped")
