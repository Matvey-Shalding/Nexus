import logging

import httpx
from aiogram import Dispatcher, Router
from aiogram.filters import CommandObject, CommandStart
from aiogram.types import Message

from api.client import APIClient
from config.settings import config
from keyboards.auth_kb import confirm_link_kb
from keyboards.reply_kb import connected_kb, not_connected_kb

router = Router()

logger = logging.getLogger(__name__)


async def raise_on_4xx_5xx(response):
    response.raise_for_status()


@router.startup()
async def on_startup(dispatcher: Dispatcher):
    client = httpx.AsyncClient(
        headers={"bot-id": config.BOT_ID},
        base_url=f"{config.API_URL}/bot/",
        event_hooks={"response": [raise_on_4xx_5xx]},
    )

    dispatcher["api"] = APIClient(client)


@router.message(CommandStart())
async def cmd_start(message: Message, command: CommandObject, api: APIClient):
    if not message.from_user:
        return

    telegram_user_id = message.from_user.id
    telegram_username = message.from_user.username
    link = command.args

    try:
        if link:
            email = await api.auth.confirm_link(telegram_user_id, link)

            await message.answer(
                f"Are you sure you want to connect your account to the following {email}",
                reply_markup=confirm_link_kb(link),
            )
        else:
            is_connected = await api.auth.check_connection(telegram_user_id)

            if is_connected:
                await message.answer(
                    f"Welcome back, {telegram_username or 'there'}!",
                    reply_markup=connected_kb,
                )
            else:
                await message.answer(
                    "Your Nexus account isn't connected yet.",
                    reply_markup=not_connected_kb,
                )

    except Exception as e:
        logger.exception(f"Failed to connect or retrieve Telegram account.{e}")
        await message.answer(
            "I couldn't verify your Nexus account. Please try again later."
        )
