import logging

import httpx
from aiogram import F, Router
from aiogram.enums import ParseMode
from aiogram.filters import Command, or_f
from aiogram.fsm.context import FSMContext
from aiogram.types.callback_query import CallbackQuery
from aiogram.types.message import Message

from api.client import APIClient
from api.errors import is_unauthenticated_error
from config.buttons import BUTTONS
from config.cache import cache
from config.callbacks import CALLBACKS, ConfirmLink
from config.messages import MESSAGES
from config.middleware import Middleware
from formatters.profile import format_profile
from handlers.task.create import clear_task_flow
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

connected_settings_router = Router()
connected_settings_router.message.middleware(Middleware())
connected_settings_router.callback_query.middleware(Middleware())


@connected_settings_router.message(or_f(F.text == BUTTONS.SETTINGS, Command("settings")))
async def open_settings(message: Message, state: FSMContext):
    await clear_task_flow(message.bot, message.chat.id, state)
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
    if not isinstance(call.message, Message):
        await call.answer()
        return

    try:
        await api.auth.connect(
            telegram_user_id=call.from_user.id,
            telegram_username=call.from_user.username or "",
            link=callback_data.link,
        )
    except httpx.HTTPStatusError as exc:
        logger.warning(
            "Failed to connect account for user %s (status %s)",
            call.from_user.id,
            exc.response.status_code,
        )
        await call.answer()
        if exc.response.status_code == 400:
            await call.message.edit_text(
                text=MESSAGES.INVALID_LINK,
                reply_markup=None,
            )
            await call.message.answer(
                text=MESSAGES.CONNECT_ACCOUNT,
                reply_markup=not_connected_kb,
            )
        elif exc.response.status_code == 409:
            is_connected = False
            try:
                is_connected = await api.auth.check_connection(call.from_user.id)
            except Exception:
                logger.exception(
                    "Failed to verify connection after 409 for user %s",
                    call.from_user.id,
                )
            if is_connected:
                cache.mark_connected(call.from_user.id)
            await call.message.edit_text(
                text=MESSAGES.ALREADY_CONNECTED,
                reply_markup=None,
            )
            await call.message.answer(
                text=MESSAGES.WELCOME_MESSAGE
                if is_connected
                else MESSAGES.CONNECT_ACCOUNT,
                reply_markup=connected_kb if is_connected else not_connected_kb,
            )
        else:
            await call.message.answer(
                MESSAGES.CONNECT_ERROR,
                reply_markup=not_connected_kb,
            )
        return
    except Exception:
        logger.exception(
            "Unexpected error connecting account for user %s", call.from_user.id
        )
        await call.answer()
        await call.message.answer(
            MESSAGES.CONNECT_ERROR,
            reply_markup=not_connected_kb,
        )
        return

    await call.answer()
    cache.mark_connected(call.from_user.id)
    await call.message.edit_text(
        text=MESSAGES.SUCCESSFUL_ACCOUNT_CONNECTION, reply_markup=None
    )
    await call.message.answer(MESSAGES.WELCOME_MESSAGE, reply_markup=connected_kb)


@connected_settings_router.callback_query(F.data == CALLBACKS.PROFILE)
async def open_profile(call: CallbackQuery, api: APIClient):
    if not isinstance(call.message, Message):
        await call.answer()
        return

    try:
        profile: Profile = await api.users.get_profile(call.from_user.id)
    except httpx.HTTPStatusError as exc:
        if is_unauthenticated_error(exc):
            raise
        logger.warning(
            "Failed to fetch profile for user %s (status %s)",
            call.from_user.id,
            exc.response.status_code,
        )
        await call.answer()
        await call.message.answer(
            MESSAGES.PROFILE_LOAD_ERROR,
            reply_markup=connected_kb,
        )
        return
    except Exception:
        logger.exception(
            "Unexpected error loading profile for user %s", call.from_user.id
        )
        await call.answer()
        await call.message.answer(
            MESSAGES.PROFILE_LOAD_ERROR,
            reply_markup=connected_kb,
        )
        return

    await call.answer()
    profile_text = format_profile(profile)
    await call.message.edit_text(
        text=profile_text.as_html(),
        parse_mode=ParseMode.HTML,
        reply_markup=back_to_settings_keyboard,
    )


@connected_settings_router.callback_query(F.data == CALLBACKS.DISCONNECT)
async def disconnect_telegram(call: CallbackQuery):
    await call.answer()

    if isinstance(call.message, Message):
        await call.message.edit_text(
            text=MESSAGES.CONFIRM_DISCONNECT,
            reply_markup=settings_disconnect_keyboard,
        )


@connected_settings_router.callback_query(F.data == CALLBACKS.CONFIRM_DISCONNECT)
async def disconnect_telegram_confirm(
    call: CallbackQuery, api: APIClient, state: FSMContext
):
    await call.answer()

    try:
        await api.auth.disconnect(call.from_user.id)
    except httpx.HTTPStatusError as exc:
        if not is_unauthenticated_error(exc):
            logger.warning(
                "Failed to disconnect account for user %s (status %s)",
                call.from_user.id,
                exc.response.status_code,
            )
            if isinstance(call.message, Message):
                await call.message.answer(
                    MESSAGES.DISCONNECTION_ERROR, reply_markup=connected_kb
                )
            return
    except Exception:
        logger.exception(
            "Unexpected error disconnecting account for user %s", call.from_user.id
        )
        if isinstance(call.message, Message):
            await call.message.answer(
                MESSAGES.DISCONNECTION_ERROR, reply_markup=connected_kb
            )
        return

    cache.invalidate(call.from_user.id)
    await state.clear()

    if isinstance(call.message, Message):
        await call.message.edit_text(
            text=MESSAGES.SUCCESSFUL_ACCOUNT_DISCONNECTION,
            reply_markup=None,
        )
        await call.message.answer(
            MESSAGES.DISCONNECTION_NOTIFICATION, reply_markup=not_connected_kb
        )


@connected_settings_router.callback_query(F.data == CALLBACKS.BACK_TO_SETTINGS)
async def back_to_settings(call: CallbackQuery):
    await call.answer()

    if isinstance(call.message, Message):
        await call.message.edit_text(
            MESSAGES.SETTINGS_MESSAGE,
            reply_markup=settings_keyboard,
        )


router.include_router(connected_settings_router)
