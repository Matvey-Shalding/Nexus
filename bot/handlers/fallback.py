import logging

from aiogram import Router
from aiogram.filters import StateFilter
from aiogram.types import Message

from api.client import APIClient
from config.cache import cache
from config.messages import MESSAGES
from keyboards.reply_kb import connected_kb, not_connected_kb

logger = logging.getLogger(__name__)
router = Router()


@router.message(StateFilter(None))
async def fallback_message(message: Message, api: APIClient | None = None):
    """Guide users back to the menu buttons when a message is unrecognized outside FSM states."""
    reply_markup = not_connected_kb
    if message.from_user:
        if cache.is_connected(message.from_user.id):
            reply_markup = connected_kb
        elif api is not None:
            try:
                is_connected = await api.auth.check_connection(message.from_user.id)
                if is_connected:
                    cache.mark_connected(message.from_user.id)
                    reply_markup = connected_kb
            except Exception:
                logger.exception(
                    "Failed to check connection status in fallback handler for user %s",
                    message.from_user.id,
                )

    await message.answer(
        MESSAGES.UNRECOGNIZED_MESSAGE,
        reply_markup=reply_markup,
    )
