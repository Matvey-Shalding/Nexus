import logging
from math import ceil
from typing import Literal

import httpx
from aiogram import F
from aiogram.dispatcher.router import Router
from aiogram.enums import ParseMode
from aiogram.filters import Command, or_f
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, Message

from api.client import APIClient
from api.errors import is_unauthenticated_error
from config.buttons import BUTTONS
from config.callbacks import CALLBACKS, TaskComplete, TaskPagination
from config.messages import MESSAGES
from config.middleware import Middleware
from config.settings import config
from formatters.tasks import format_tasks_message
from keyboards.reply_kb import connected_kb
from keyboards.task_kb import task_pagination_kb

logger = logging.getLogger(__name__)
router = Router()

router.message.middleware(Middleware())
router.callback_query.middleware(Middleware())


def _normalize_scope(scope: str) -> Literal["today", "all"]:
    return "all" if scope == "all" else "today"


async def _fetch_tasks_page(
    api: APIClient,
    user_id: int,
    page: int,
    scope: Literal["today", "all"] = "today",
) -> tuple[str, InlineKeyboardMarkup | None]:
    target_page = max(0, page)
    response = await api.tasks.get(user_id, target_page, scope=scope)
    tasks = response.tasks
    total_count = response.total_count
    pages = ceil(total_count / config.TASKS_PER_PAGE) if total_count > 0 else 0

    # Clamp to the last valid page if tasks were removed on another client
    if not tasks and pages > 0 and target_page >= pages:
        target_page = pages - 1
        response = await api.tasks.get(user_id, target_page, scope=scope)
        tasks = response.tasks
        total_count = response.total_count
        pages = ceil(total_count / config.TASKS_PER_PAGE) if total_count > 0 else 0

    return (
        format_tasks_message(tasks, scope=scope),
        task_pagination_kb(target_page, pages, tasks, scope=scope),
    )


async def _send_tasks_list(
    message: Message,
    api: APIClient,
    scope: Literal["today", "all"],
) -> None:
    if not message.from_user:
        return

    try:
        text, inline_markup = await _fetch_tasks_page(
            api, message.from_user.id, 0, scope=scope
        )
        await message.answer(
            text=text,
            reply_markup=inline_markup or connected_kb,
            parse_mode=ParseMode.HTML,
        )
    except httpx.HTTPStatusError as exc:
        if is_unauthenticated_error(exc):
            raise
        logger.warning(
            "Failed to fetch %s tasks for user %s (status %s)",
            scope,
            message.from_user.id,
            exc.response.status_code,
        )
        await message.answer(MESSAGES.TASK_FETCH_ERROR, reply_markup=connected_kb)
    except Exception:
        logger.exception(
            "Unexpected error fetching %s tasks for user %s",
            scope,
            message.from_user.id,
        )
        await message.answer(MESSAGES.TASK_FETCH_ERROR, reply_markup=connected_kb)


@router.message(or_f(F.text == BUTTONS.TODAY_TASKS, Command("today")))
async def get_today_tasks(message: Message, api: APIClient):
    await _send_tasks_list(message, api, scope="today")


@router.message(or_f(F.text == BUTTONS.ALL_TASKS, Command("all")))
async def get_all_tasks(message: Message, api: APIClient):
    await _send_tasks_list(message, api, scope="all")


@router.callback_query(TaskComplete.filter(F.action == CALLBACKS.COMPLETE_TASK))
async def complete_task(
    call: CallbackQuery, callback_data: TaskComplete, api: APIClient
):
    if not isinstance(call.message, Message):
        await call.answer()
        return

    scope = _normalize_scope(callback_data.scope)
    toast = MESSAGES.TASK_COMPLETED_TOAST

    try:
        await api.tasks.complete_task(call.from_user.id, callback_data.id)
    except httpx.HTTPStatusError as exc:
        if is_unauthenticated_error(exc):
            raise
        logger.warning(
            "Failed to complete task %s for user %s (status %s)",
            callback_data.id,
            call.from_user.id,
            exc.response.status_code,
        )
        if exc.response.status_code == 404:
            toast = MESSAGES.TASK_NOT_FOUND_TOAST
        else:
            await call.answer()
            await call.message.answer(
                MESSAGES.TASK_COMPLETE_ERROR, reply_markup=connected_kb
            )
            return
    except Exception:
        logger.exception(
            "Unexpected error completing task %s for user %s",
            callback_data.id,
            call.from_user.id,
        )
        await call.answer()
        await call.message.answer(
            MESSAGES.TASK_COMPLETE_ERROR, reply_markup=connected_kb
        )
        return

    try:
        text, reply_markup = await _fetch_tasks_page(
            api, call.from_user.id, callback_data.current_page, scope=scope
        )
    except httpx.HTTPStatusError as exc:
        if is_unauthenticated_error(exc):
            raise
        logger.warning(
            "Failed to refresh tasks after completing %s for user %s (status %s)",
            callback_data.id,
            call.from_user.id,
            exc.response.status_code,
        )
        await call.answer(toast)
        await call.message.answer(MESSAGES.TASK_FETCH_ERROR, reply_markup=connected_kb)
        return
    except Exception:
        logger.exception(
            "Unexpected error refreshing tasks after completing %s for user %s",
            callback_data.id,
            call.from_user.id,
        )
        await call.answer(toast)
        await call.message.answer(MESSAGES.TASK_FETCH_ERROR, reply_markup=connected_kb)
        return

    await call.answer(toast)
    await call.message.edit_text(
        text,
        reply_markup=reply_markup,
        parse_mode=ParseMode.HTML,
    )


@router.callback_query(
    TaskPagination.filter(
        F.action.in_({CALLBACKS.TASK_PAGINATION_NEXT, CALLBACKS.TASK_PAGINATION_BACK})
    )
)
async def handle_task_pagination_next(
    call: CallbackQuery, callback_data: TaskPagination, api: APIClient
):
    if not isinstance(call.message, Message):
        await call.answer()
        return

    scope = _normalize_scope(callback_data.scope)
    offset = 1 if callback_data.action == CALLBACKS.TASK_PAGINATION_NEXT else -1
    target_page = max(0, callback_data.current_page + offset)

    try:
        text, reply_markup = await _fetch_tasks_page(
            api, call.from_user.id, target_page, scope=scope
        )
    except httpx.HTTPStatusError as exc:
        if is_unauthenticated_error(exc):
            raise
        logger.warning(
            "Failed to paginate tasks for user %s (status %s)",
            call.from_user.id,
            exc.response.status_code,
        )
        await call.answer()
        await call.message.answer(MESSAGES.TASK_FETCH_ERROR, reply_markup=connected_kb)
        return
    except Exception:
        logger.exception("Error while paginating tasks for user %s", call.from_user.id)
        await call.answer()
        await call.message.answer(MESSAGES.TASK_FETCH_ERROR, reply_markup=connected_kb)
        return

    await call.answer()
    await call.message.edit_text(
        text,
        reply_markup=reply_markup,
        parse_mode=ParseMode.HTML,
    )


@router.callback_query(F.data == "noop")
async def noop_callback(call: CallbackQuery):
    await call.answer()
