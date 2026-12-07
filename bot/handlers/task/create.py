import html
import logging
from datetime import date
from typing import cast

import dateparser
import httpx
from aiogram import Bot, F, Router
from aiogram.exceptions import TelegramBadRequest
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message
from aiogram.types.callback_query import CallbackQuery

from api.client import APIClient
from config.buttons import BUTTONS
from config.callbacks import CALLBACKS, TaskDate, TaskPriority
from config.messages import MESSAGES
from config.middleware import Middleware
from config.priority import PRIORITY_LABELS
from keyboards.task_kb import (
    confirm_task_creation_kb,
    enter_date_kb,
    enter_priority_kb,
    enter_title_kb,
)
from schemas.task import TaskData

logger = logging.getLogger(__name__)
router = Router()

router.message.middleware(Middleware())
router.callback_query.middleware(Middleware())


class Tasks(StatesGroup):
    title = State()
    date = State()
    priority = State()
    confirm = State()


def _format_draft_summary(data: TaskData) -> str:
    title = html.escape(data.get("title", ""))
    date_val = data.get("date")
    priority_val = data.get("priority")

    lines = [f"<b>Task:</b> {title}"]
    if "date" in data:
        lines.append(f"<b>Date:</b> {html.escape(date_val) if date_val else 'No date'}")
    if priority_val is not None:
        lines.append(f"<b>Priority:</b> {PRIORITY_LABELS.get(priority_val)}")

    return "\n".join(lines)


async def _clear_previous_keyboard(bot: Bot | None, chat_id: int, msg_id: int | None):
    if not bot or not msg_id:
        return
    try:
        await bot.edit_message_reply_markup(
            chat_id=chat_id,
            message_id=msg_id,
            reply_markup=None,
        )
    except TelegramBadRequest:
        pass


@router.message(F.text == BUTTONS.NEW_TASK)
async def create_new_task(message: Message, state: FSMContext):
    data = cast(TaskData, await state.get_data())
    await _clear_previous_keyboard(
        message.bot, message.chat.id, data.get("active_msg_id")
    )

    await state.clear()
    await state.set_state(Tasks.title)
    sent = await message.answer(text=MESSAGES.ENTER_TITLE, reply_markup=enter_title_kb)
    await state.update_data(active_msg_id=sent.message_id)


@router.callback_query(F.data == CALLBACKS.TASK_BACK)
async def go_back(call: CallbackQuery, state: FSMContext):
    current_state = await state.get_state()
    if current_state is None or not isinstance(call.message, Message):
        await call.answer("This prompt is no longer active.")
        return

    await call.answer()
    data = cast(TaskData, await state.get_data())

    match current_state:
        case Tasks.date.state:
            data.pop("title", None)
            await state.set_data(data)
            await state.set_state(Tasks.title)
            await call.message.edit_text(
                text=MESSAGES.ENTER_TITLE,
                reply_markup=enter_title_kb,
            )

        case Tasks.priority.state:
            data.pop("date", None)
            await state.set_data(data)
            await state.set_state(Tasks.date)
            await call.message.edit_text(
                text=f"{_format_draft_summary(data)}\n\n{MESSAGES.ENTER_DATE}",
                reply_markup=enter_date_kb(),
            )

        case Tasks.confirm.state:
            data.pop("priority", None)
            await state.set_data(data)
            await state.set_state(Tasks.priority)
            await call.message.edit_text(
                text=f"{_format_draft_summary(data)}\n\n{MESSAGES.ENTER_PRIORITY}",
                reply_markup=enter_priority_kb,
            )


@router.message(Tasks.title)
async def process_task_title(message: Message, state: FSMContext):
    data = cast(TaskData, await state.get_data())
    await _clear_previous_keyboard(
        message.bot, message.chat.id, data.get("active_msg_id")
    )

    if message.text is None or not message.text.strip():
        sent = await message.answer(
            text=MESSAGES.ENTER_TITLE, reply_markup=enter_title_kb
        )
        await state.update_data(active_msg_id=sent.message_id)
        return

    await state.update_data(title=message.text.strip())
    await state.set_state(Tasks.date)

    updated_data = cast(TaskData, await state.get_data())
    sent = await message.answer(
        text=f"{_format_draft_summary(updated_data)}\n\n{MESSAGES.ENTER_DATE}",
        reply_markup=enter_date_kb(),
    )
    await state.update_data(active_msg_id=sent.message_id)


@router.message(Tasks.date)
async def process_task_date(message: Message, state: FSMContext):
    data = cast(TaskData, await state.get_data())
    await _clear_previous_keyboard(
        message.bot, message.chat.id, data.get("active_msg_id")
    )

    if not message.text:
        sent = await message.answer(
            text=MESSAGES.ERROR_ENTERING_DATE,
            reply_markup=enter_date_kb(),
        )
        await state.update_data(active_msg_id=sent.message_id)
        return

    parsed_date = dateparser.parse(
        message.text, settings={"PREFER_DATES_FROM": "future"}
    )
    if parsed_date is None:
        sent = await message.answer(
            text=MESSAGES.ERROR_ENTERING_DATE,
            reply_markup=enter_date_kb(),
        )
        await state.update_data(active_msg_id=sent.message_id)
        return

    if parsed_date.date() < date.today():
        sent = await message.answer(
            text=MESSAGES.EXPIRED_DATE,
            reply_markup=enter_date_kb(),
        )
        await state.update_data(active_msg_id=sent.message_id)
        return

    await state.update_data(date=parsed_date.date().isoformat())
    await state.set_state(Tasks.priority)

    updated_data = cast(TaskData, await state.get_data())
    sent = await message.answer(
        text=f"{_format_draft_summary(updated_data)}\n\n{MESSAGES.ENTER_PRIORITY}",
        reply_markup=enter_priority_kb,
    )
    await state.update_data(active_msg_id=sent.message_id)


@router.callback_query(Tasks.date, TaskDate.filter(F.action == CALLBACKS.TASK_DATE))
async def process_task_date_button(
    call: CallbackQuery, callback_data: TaskDate, state: FSMContext
):
    await call.answer()
    await state.update_data(date=callback_data.date)
    await state.set_state(Tasks.priority)

    data = cast(TaskData, await state.get_data())
    if isinstance(call.message, Message):
        await call.message.edit_text(
            text=f"{_format_draft_summary(data)}\n\n{MESSAGES.ENTER_PRIORITY}",
            reply_markup=enter_priority_kb,
        )


@router.callback_query(
    Tasks.priority, TaskPriority.filter(F.action == CALLBACKS.TASK_PRIORITY)
)
async def process_priority(
    call: CallbackQuery, callback_data: TaskPriority, state: FSMContext
):
    await call.answer()
    await state.update_data(priority=callback_data.priority)
    await state.set_state(Tasks.confirm)

    data = cast(TaskData, await state.get_data())
    if isinstance(call.message, Message):
        await call.message.edit_text(
            text=_format_draft_summary(data),
            reply_markup=confirm_task_creation_kb,
        )


@router.callback_query(F.data == CALLBACKS.CANCEL_TASK)
async def cancel_task(call: CallbackQuery, state: FSMContext):
    current_state = await state.get_state()
    if current_state is None:
        await call.answer("Nothing to cancel.")
        return

    await call.answer()
    await state.clear()

    if isinstance(call.message, Message):
        await call.message.edit_text("Task creation cancelled.")


@router.callback_query(Tasks.confirm, F.data == CALLBACKS.CREATE_TASK)
async def create_task(call: CallbackQuery, state: FSMContext, api: APIClient):
    await call.answer()
    data = cast(TaskData, await state.get_data())

    try:
        await api.tasks.create(data, call.from_user.id)
        await state.clear()

        if isinstance(call.message, Message):
            await call.message.edit_text("✅ Task created successfully.")
    except httpx.HTTPStatusError as e:
        logger.exception("Failed to create task for user %s", call.from_user.id)
        if isinstance(call.message, Message):
            await call.message.answer("Something went wrong. Please try again.")
        if e.response.status_code == 404:
            raise
