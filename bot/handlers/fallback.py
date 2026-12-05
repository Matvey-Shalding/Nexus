import logging

from aiogram import Router
from aiogram.filters import StateFilter
from aiogram.types import Message

from api.client import APIClient
from keyboards.reply_kb import connected_kb, not_connected_kb

logger = logging.getLogger(__name__)
router = Router()


@router.message(StateFilter(None))
async def fallback_message(message: Message, api: APIClient | None = None):
    """Guide users back to the menu buttons when a message is unrecognized outside FSM states."""
    reply_markup = None
    if api is not None and message.from_user:
        try:
            is_connected = await api.auth.check_connection(message.from_user.id)
            reply_markup = connected_kb if is_connected else not_connected_kb
        except Exception:
            logger.exception(
                "Failed to check connection status in fallback handler for user %s",
                message.from_user.id,
            )

    await message.answer(
        "I didn't recognize that. Please use the menu buttons below.",
        reply_markup=reply_markup,
    )
