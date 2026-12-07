import html
import logging
from datetime import date
from typing import cast

import dateparser
import httpx
from aiogram import Bot, F, Router
from aiogram.dispatcher.event.bases import SkipHandler
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import Command, StateFilter, or_f
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message
from aiogram.types.callback_query import CallbackQuery

from api.client import APIClient
from api.errors import is_unauthenticated_error
from config.buttons import BUTTONS
from config.callbacks import CALLBACKS, TaskDate, TaskPriority
from config.messages import MESSAGES
from config.middleware import Middleware
from config.priority import PRIORITY_LABELS
from keyboards.reply_kb import connected_kb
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

MENU_BUTTONS = {BUTTONS.TODAY_TASKS, BUTTONS.ALL_TASKS, BUTTONS.SETTINGS}


class Tasks(StatesGroup):
    title = State()
    date = State()
    priority = State()
    confirm = State()


def _format_draft_summary(data: TaskData) -> str:
    title = html.escape(data.get("title", ""))
    lines = [f"<b>Task:</b> {title}"]

    if "date" in data:
        date_val = data.get("date")
        if date_val:
            try:
                formatted_date = date.fromisoformat(date_val).strftime("%b %d, %Y")
            except ValueError:
                formatted_date = html.escape(date_val)
        else:
            formatted_date = "No date"
        lines.append(f"<b>Date:</b> {formatted_date}")

    priority_val = data.get("priority")
    if priority_val is not None:
        priority_label = PRIORITY_LABELS.get(priority_val, "Default")
        lines.append(f"<b>Priority:</b> {html.escape(priority_label)}")

    return "\n".join(lines)


async def _clear_previous_keyboard(
    bot: Bot | None, chat_id: int, msg_id: int | None
) -> None:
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


async def clear_task_flow(
    bot: Bot | None, chat_id: int, state: FSMContext
) -> bool:
    """Clear any active task creation inline keyboard and FSM state."""
    current_state = await state.get_state()
    data = cast(TaskData, await state.get_data())
    await _clear_previous_keyboard(bot, chat_id, data.get("active_msg_id"))
    if current_state is not None or data:
        await state.clear()
        return True
    return False


@router.message(or_f(F.text == BUTTONS.NEW_TASK, Command("new")))
async def create_new_task(message: Message, state: FSMContext):
    await clear_task_flow(message.bot, message.chat.id, state)

    await state.set_state(Tasks.title)
    sent = await message.answer(text=MESSAGES.ENTER_TITLE, reply_markup=enter_title_kb)
    await state.update_data(active_msg_id=sent.message_id)


@router.message(Command("cancel"))
async def cmd_cancel(message: Message, state: FSMContext):
    was_active = await clear_task_flow(message.bot, message.chat.id, state)
    text = MESSAGES.TASK_CANCELLED if was_active else MESSAGES.NOTHING_TO_CANCEL
    await message.answer(text=text, reply_markup=connected_kb)


@router.message(
    StateFilter(Tasks),
    or_f(F.text.in_(MENU_BUTTONS), Command("today", "all", "settings")),
)
async def exit_task_flow_on_menu(message: Message, state: FSMContext):
    await clear_task_flow(message.bot, message.chat.id, state)
    raise SkipHandler


@router.callback_query(F.data == CALLBACKS.TASK_BACK)
async def go_back(call: CallbackQuery, state: FSMContext):
    current_state = await state.get_state()
    if current_state is None or not isinstance(call.message, Message):
        await call.answer(MESSAGES.PROMPT_INACTIVE)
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


@router.message(Tasks.title, ~F.text.in_(MENU_BUTTONS), ~F.text.startswith("/"))
async def process_task_title(message: Message, state: FSMContext):
    data = cast(TaskData, await state.get_data())
    await _clear_previous_keyboard(
        message.bot, message.chat.id, data.get("active_msg_id")
    )

    if message.text is None or not message.text.strip():
        sent = await message.answer(
            text=MESSAGES.ENTER_TITLE_INVALID, reply_markup=enter_title_kb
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


@router.message(Tasks.date, ~F.text.in_(MENU_BUTTONS), ~F.text.startswith("/"))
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


@router.message(
    StateFilter(Tasks.priority, Tasks.confirm),
    ~F.text.in_(MENU_BUTTONS),
    ~F.text.startswith("/"),
)
async def remind_task_buttons(message: Message):
    await message.answer(MESSAGES.USE_TASK_BUTTONS, reply_markup=connected_kb)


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
        await call.answer(MESSAGES.NOTHING_TO_CANCEL)
        return

    await call.answer()
    await state.clear()

    if isinstance(call.message, Message):
        await call.message.edit_text(MESSAGES.TASK_CANCELLED, reply_markup=None)


@router.callback_query(Tasks.confirm, F.data == CALLBACKS.CREATE_TASK)
async def create_task(call: CallbackQuery, state: FSMContext, api: APIClient):
    data = cast(TaskData, await state.get_data())

    try:
        await api.tasks.create(data, call.from_user.id)
    except httpx.HTTPStatusError as exc:
        if is_unauthenticated_error(exc):
            raise
        logger.warning(
            "Failed to create task for user %s (status %s)",
            call.from_user.id,
            exc.response.status_code,
        )
        await call.answer()
        if isinstance(call.message, Message):
            await call.message.answer(
                MESSAGES.TASK_CREATE_ERROR, reply_markup=connected_kb
            )
        return
    except Exception:
        logger.exception("Unexpected error creating task for user %s", call.from_user.id)
        await call.answer()
        if isinstance(call.message, Message):
            await call.message.answer(
                MESSAGES.TASK_CREATE_ERROR, reply_markup=connected_kb
            )
        return

    await call.answer()
    await state.clear()

    if isinstance(call.message, Message):
        await call.message.edit_text(MESSAGES.TASK_CREATED, reply_markup=None)
