import logging

import httpx
from aiogram import F, Router
from aiogram.types.callback_query import CallbackQuery
from aiogram.types.message import Message

from api.client import APIClient
from config.buttons import BUTTONS
from config.cache import cache
from config.callbacks import CALLBACKS, ConfirmLink
from config.messages import MESSAGES
from formatters.profile import format_profile
from keyboards.reply_kb import connected_kb, not_connected_kb
from keyboards.settings_kb import (
    back_to_settings_keyboard,
    settings_connect_keyboard,
    settings_disconnect_keyboard,
    settings_keyboard,
)
from schemas.user import Profile

logger = logging.getLogger(__name__)
router = Router()


@router.message(F.text == BUTTONS.SETTINGS)
async def open_settings(message: Message):
    await message.answer(
        MESSAGES.SETTINGS_MESSAGE,
        reply_markup=settings_keyboard,
    )


@router.message(F.text == BUTTONS.CONNECT)
async def connect_account(message: Message):
    await message.answer(
        MESSAGES.CONNECT_ACCOUNT,
        reply_markup=settings_connect_keyboard,
    )


@router.callback_query(F.data == CALLBACKS.REJECT_CONFIRM)
async def reject_confirm(call: CallbackQuery):
    await call.answer()

    if isinstance(call.message, Message):
        await call.message.edit_text(
            text=MESSAGES.REJECTED_LINK_CONFIRMATION,
            reply_markup=None,
        )
        await call.message.answer(
            text=MESSAGES.CONNECT_ACCOUNT,
            reply_markup=not_connected_kb,
        )


@router.callback_query(ConfirmLink.filter(F.action == CALLBACKS.CONFIRM))
async def confirm_link_yes(
    call: CallbackQuery, callback_data: ConfirmLink, api: APIClient
):
    await call.answer()

    if not isinstance(call.message, Message):
        return

    try:
        await api.auth.connect(
            telegram_user_id=call.from_user.id,
            telegram_username=call.from_user.username or "",
            link=callback_data.link,
        )
        await call.message.edit_text(
            text=MESSAGES.SUCCESSFUL_ACCOUNT_CONNECTION, reply_markup=None
        )
        await call.message.answer(MESSAGES.WELCOME_MESSAGE, reply_markup=connected_kb)
        cache.mark_connected(call.from_user.id)
    except httpx.HTTPStatusError as exc:
        logger.warning(
            "Failed to connect account for user %s (status %s)",
            call.from_user.id,
            exc.response.status_code,
        )
        if exc.response.status_code == 400:
            await call.message.edit_text(
                text="This connection link is invalid or has expired. Please generate a new link in Nexus.",
                reply_markup=None,
            )
        elif exc.response.status_code == 409:
            await call.message.edit_text(
                text="Your Telegram account is already connected.",
                reply_markup=None,
            )
        else:
            await call.message.answer(
                "Could not connect your account. Please try again later."
            )
        if exc.response.status_code == 404:
            raise
    except Exception:
        logger.exception(
            "Unexpected error connecting account for user %s", call.from_user.id
        )
        await call.message.answer(
            "Could not connect your account. Please try again later."
        )


@router.callback_query(F.data == CALLBACKS.PROFILE)
async def open_profile(call: CallbackQuery, api: APIClient):
    await call.answer()

    if not isinstance(call.message, Message):
        return

    try:
        profile: Profile = await api.users.get_profile(call.from_user.id)
        profile_text = format_profile(profile)

        await call.message.edit_text(
            text=profile_text.as_html(),
            parse_mode="HTML",
            reply_markup=back_to_settings_keyboard,
        )
    except httpx.HTTPStatusError as exc:
        logger.warning(
            "Failed to fetch profile for user %s (status %s)",
            call.from_user.id,
            exc.response.status_code,
        )
        if exc.response.status_code == 404:
            await call.message.edit_text(
                text="Your Nexus account is not connected.",
                reply_markup=None,
            )
            await call.message.answer(
                text=MESSAGES.CONNECT_ACCOUNT,
                reply_markup=not_connected_kb,
            )
        else:
            await call.message.answer(
                "Could not load your profile. Please try again later."
            )
        if exc.response.status_code == 404:
            raise
    except Exception:
        logger.exception(
            "Unexpected error loading profile for user %s", call.from_user.id
        )
        await call.message.answer(
            "Could not load your profile. Please try again later."
        )


@router.callback_query(F.data == CALLBACKS.DISCONNECT)
async def disconnect_telegram(call: CallbackQuery):
    await call.answer()

    if not call.message:
        return

    if isinstance(call.message, Message):
        await call.message.edit_text(
            text=MESSAGES.CONFIRM_DISCONNECT,
            reply_markup=settings_disconnect_keyboard,
        )


@router.callback_query(F.data == CALLBACKS.CONFIRM_DISCONNECT)
async def disconnect_telegram_confirm(call: CallbackQuery, api: APIClient):
    await call.answer()

    if not call.message:
        return

    try:
        await api.auth.disconnect(call.from_user.id)

        if isinstance(call.message, Message):
            await call.message.edit_text(
                text=MESSAGES.SUCCESSFUL_ACCOUNT_DISCONNECTION,
            )
            await call.message.answer(
                MESSAGES.DISCONNECTION_NOTIFICATION, reply_markup=not_connected_kb
            )
            cache.invalidate(call.from_user.id)

    except Exception as _:
        await call.message.answer(MESSAGES.DISCONNECTION_ERROR)


@router.callback_query(F.data == CALLBACKS.BACK_TO_SETTINGS)
async def back_to_settings(call: CallbackQuery):
    await call.answer()

    if not call.message:
        return

    if isinstance(call.message, Message):
        await call.message.edit_text(
            MESSAGES.SETTINGS_MESSAGE,
            reply_markup=settings_keyboard,
        )
