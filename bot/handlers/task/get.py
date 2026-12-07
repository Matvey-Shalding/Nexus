import logging
from math import ceil

import httpx
from aiogram import F
from aiogram.dispatcher.router import Router
from aiogram.enums import ParseMode
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, Message

from api.client import APIClient
from config.buttons import BUTTONS
from config.callbacks import CALLBACKS, TaskComplete, TaskPagination
from config.middleware import Middleware
from config.settings import config
from formatters.tasks import format_tasks_message
from keyboards.task_kb import task_pagination_kb

logger = logging.getLogger(__name__)
router = Router()

router.message.middleware(middleware=Middleware())
router.callback_query.middleware(Middleware())


async def _fetch_tasks_page(
    api: APIClient, user_id: int, page: int
) -> tuple[str, InlineKeyboardMarkup | None]:
    target_page = max(0, page)
    response = await api.tasks.get(user_id, target_page)
    tasks = response.tasks
    total_count = response.total_count
    pages = ceil(total_count / config.TASKS_PER_PAGE) if total_count > 0 else 0

    # Clamp to the last valid page if tasks were removed on another client
    if not tasks and pages > 0 and target_page >= pages:
        target_page = pages - 1
        response = await api.tasks.get(user_id, target_page)
        tasks = response.tasks
        total_count = response.total_count
        pages = ceil(total_count / config.TASKS_PER_PAGE) if total_count > 0 else 0

    return format_tasks_message(tasks), task_pagination_kb(target_page, pages, tasks)


@router.message(F.text == BUTTONS.TODAY_TASKS)
async def get_today_tasks(message: Message, api: APIClient):
    if not message.from_user:
        return

    try:
        text, reply_markup = await _fetch_tasks_page(api, message.from_user.id, 0)
        await message.answer(
            text=text,
            reply_markup=reply_markup,
            parse_mode=ParseMode.HTML,
        )
    except httpx.HTTPStatusError as e:
        logger.exception("Error while fetching tasks for user %s", message.from_user.id)
        await message.answer("Error while fetching tasks")
        if e.response.status_code == 404:
            raise


@router.callback_query(TaskComplete.filter(F.action == CALLBACKS.COMPLETE_TASK))
async def complete_task(
    call: CallbackQuery, callback_data: TaskComplete, api: APIClient
):
    await call.answer()

    if not isinstance(call.message, Message):
        return

    try:
        await api.tasks.complete_task(call.from_user.id, callback_data.id)
        text, reply_markup = await _fetch_tasks_page(
            api, call.from_user.id, callback_data.current_page
        )
        await call.message.edit_text(
            text,
            reply_markup=reply_markup,
            parse_mode=ParseMode.HTML,
        )
    except httpx.HTTPStatusError as exc:
        logger.warning(
            "Failed to complete task %s for user %s (status %s)",
            callback_data.id,
            call.from_user.id,
            exc.response.status_code,
        )
        if exc.response.status_code == 404:
            await call.message.answer(
                "This task no longer exists or your account is disconnected."
            )
            raise
        else:
            await call.message.answer("Error while completing task")
    except Exception:
        logger.exception(
            "Unexpected error completing task %s for user %s",
            callback_data.id,
            call.from_user.id,
        )
        await call.message.answer("Error while completing task")


@router.callback_query(
    TaskPagination.filter(
        F.action.in_({CALLBACKS.TASK_PAGINATION_NEXT, CALLBACKS.TASK_PAGINATION_BACK})
    )
)
async def handle_task_pagination_next(
    call: CallbackQuery, callback_data: TaskPagination, api: APIClient
):
    await call.answer()

    if not isinstance(call.message, Message):
        return

    try:
        offset = 1 if callback_data.action == CALLBACKS.TASK_PAGINATION_NEXT else -1
        target_page = max(0, callback_data.current_page + offset)
        text, reply_markup = await _fetch_tasks_page(
            api, call.from_user.id, target_page
        )
        await call.message.edit_text(
            text,
            reply_markup=reply_markup,
            parse_mode=ParseMode.HTML,
        )
    except Exception:
        logger.exception("Error while paginating tasks for user %s", call.from_user.id)
        await call.message.answer("Error while fetching tasks")


@router.callback_query(F.data == "noop")
async def noop_callback(call: CallbackQuery):
    await call.answer()
