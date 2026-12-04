from math import ceil

from aiogram import F
from aiogram.dispatcher.router import Router
from aiogram.enums import ParseMode
from aiogram.types import CallbackQuery, Message

from api.client import APIClient
from config.buttons import BUTTONS
from config.callbacks import CALLBACKS, TaskComplete, TaskPagination
from config.settings import config
from formatters.tasks import format_tasks_message
from keyboards.task_kb import task_pagination_kb

router = Router()


@router.message(F.text == BUTTONS.TODAY_TASKS)
async def get_today_tasks(message: Message, api: APIClient):
    if message.from_user:
        try:
            response = await api.tasks.get(message.from_user.id)

            tasks = response.tasks

            total_count = response.total_count

            pages = ceil(total_count / config.TASKS_PER_PAGE)
            await message.answer(
                text=format_tasks_message(tasks),
                reply_markup=task_pagination_kb(0, pages, tasks),
                parse_mode=ParseMode.HTML,
            )
        except Exception as e:
            await message.answer("Error while fetching tasks")
            print(e)


@router.callback_query(TaskComplete.filter(F.action == CALLBACKS.COMPLETE_TASK))
async def complete_task(
    call: CallbackQuery, callback_data: TaskComplete, api: APIClient
):
    await call.answer()

    if isinstance(call.message, Message) and call.message.from_user:
        await api.tasks.complete_task(call.from_user.id, callback_data.id)

        response = await api.tasks.get(call.from_user.id, callback_data.current_page)

        tasks = response.tasks

        total_count = response.total_count

        pages = ceil(total_count / config.TASKS_PER_PAGE)
        await call.message.edit_text(
            format_tasks_message(tasks),
            reply_markup=task_pagination_kb(callback_data.current_page, pages, tasks),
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
    await call.answer()
    if isinstance(call.message, Message) and call.message.from_user:
        try:
            offset = 1 if callback_data.action == CALLBACKS.TASK_PAGINATION_NEXT else -1

            response = await api.tasks.get(
                call.from_user.id, callback_data.current_page + offset
            )

            tasks = response.tasks

            total_count = response.total_count

            pages = ceil(total_count / config.TASKS_PER_PAGE)
            await call.message.edit_text(
                format_tasks_message(tasks),
                reply_markup=task_pagination_kb(
                    callback_data.current_page + offset, pages, tasks
                ),
                parse_mode=ParseMode.HTML,
            )
        except Exception as e:
            await call.message.answer("Error while fetching tasks")
            print(e)
