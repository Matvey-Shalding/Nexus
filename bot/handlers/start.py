import html
import logging

import httpx
from aiogram import Router
from aiogram.filters import CommandObject, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from api.client import APIClient
from config.cache import cache
from config.messages import MESSAGES
from handlers.task.create import clear_task_flow
from keyboards.auth_kb import confirm_link_kb
from keyboards.reply_kb import connected_kb, not_connected_kb

router = Router()

logger = logging.getLogger(__name__)


@router.message(CommandStart())
async def cmd_start(
    message: Message,
    command: CommandObject,
    api: APIClient,
    state: FSMContext,
):
    if not message.from_user:
        return

    await clear_task_flow(message.bot, message.chat.id, state)

    telegram_user_id = message.from_user.id
    display_name = (
        message.from_user.first_name or message.from_user.username or "there"
    )
    link = command.args

    try:
        if link:
            email = await api.auth.confirm_link(telegram_user_id, link)
            await message.answer(
                f"Connect your Telegram account to <b>{html.escape(email)}</b>?",
                reply_markup=confirm_link_kb(link),
            )
            return

        is_connected = await api.auth.check_connection(telegram_user_id)
        if is_connected:
            cache.mark_connected(telegram_user_id)
            await message.answer(
                f"Welcome back, {html.escape(display_name)}! Use the menu below to manage your tasks.",
                reply_markup=connected_kb,
            )
        else:
            cache.invalidate(telegram_user_id)
            await message.answer(
                MESSAGES.NOT_CONNECTED,
                reply_markup=not_connected_kb,
            )
    except httpx.HTTPStatusError as exc:
        logger.warning(
            "HTTP %s during /start for user %s",
            exc.response.status_code,
            telegram_user_id,
        )
        if link and exc.response.status_code == 400:
            await message.answer(
                MESSAGES.INVALID_LINK,
                reply_markup=not_connected_kb,
            )
        elif link and exc.response.status_code == 409:
            is_connected = False
            try:
                is_connected = await api.auth.check_connection(telegram_user_id)
            except Exception:
                logger.exception(
                    "Failed to check connection after 409 for user %s",
                    telegram_user_id,
                )
            if is_connected:
                cache.mark_connected(telegram_user_id)
            await message.answer(
                MESSAGES.ALREADY_CONNECTED,
                reply_markup=connected_kb if is_connected else not_connected_kb,
            )
        else:
            await message.answer(
                MESSAGES.VERIFY_ACCOUNT_ERROR,
                reply_markup=not_connected_kb,
            )
    except Exception:
        logger.exception("Failed to connect or retrieve Telegram account")
        await message.answer(
            MESSAGES.VERIFY_ACCOUNT_ERROR,
            reply_markup=not_connected_kb,
        )
