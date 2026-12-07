from datetime import date, timedelta

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from config.buttons import BUTTONS
from config.callbacks import (
    CALLBACKS,
    TaskComplete,
    TaskDate,
    TaskPagination,
    TaskPriority,
)
from config.priority import PRIORITY
from schemas.task import TaskResponse

enter_title_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text=BUTTONS.CANCEL, callback_data=CALLBACKS.CANCEL_TASK)]
    ]
)


def enter_date_kb():
    today = date.today()
    tomorrow = today + timedelta(days=1)
    this_week_end = today + timedelta(days=7 - today.isoweekday())
    next_week_start = today + timedelta(days=8 - today.isoweekday())

    keyboard_layout = [
        [
            InlineKeyboardButton(
                text=BUTTONS.NO_DATE,
                callback_data=TaskDate(action=CALLBACKS.TASK_DATE, date=None).pack(),
            ),
            InlineKeyboardButton(
                text=BUTTONS.TODAY,
                callback_data=TaskDate(
                    action=CALLBACKS.TASK_DATE, date=today.isoformat()
                ).pack(),
            ),
            InlineKeyboardButton(
                text=BUTTONS.TOMORROW,
                callback_data=TaskDate(
                    action=CALLBACKS.TASK_DATE, date=tomorrow.isoformat()
                ).pack(),
            ),
        ]
    ]

    if today.isoweekday() < 6:
        keyboard_layout.append(
            [
                InlineKeyboardButton(
                    text=BUTTONS.THIS_WEEK,
                    callback_data=TaskDate(
                        action=CALLBACKS.TASK_DATE, date=this_week_end.isoformat()
                    ).pack(),
                ),
                InlineKeyboardButton(
                    text=BUTTONS.NEXT_WEEK,
                    callback_data=TaskDate(
                        action=CALLBACKS.TASK_DATE, date=next_week_start.isoformat()
                    ).pack(),
                ),
            ]
        )
    else:
        keyboard_layout.append(
            [
                InlineKeyboardButton(
                    text=BUTTONS.NEXT_WEEK,
                    callback_data=TaskDate(
                        action=CALLBACKS.TASK_DATE, date=next_week_start.isoformat()
                    ).pack(),
                ),
            ]
        )

    keyboard_layout.append(
        [
            InlineKeyboardButton(
                text=BUTTONS.CANCEL, callback_data=CALLBACKS.CANCEL_TASK
            ),
            InlineKeyboardButton(
                text=BUTTONS.GO_BACK, callback_data=CALLBACKS.TASK_BACK
            ),
        ]
    )

    return InlineKeyboardMarkup(inline_keyboard=keyboard_layout)


enter_priority_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text=BUTTONS.HIGH_PRIORITY,
                callback_data=TaskPriority(
                    action=CALLBACKS.TASK_PRIORITY, priority=PRIORITY.HIGH.value
                ).pack(),
            ),
            InlineKeyboardButton(
                text=BUTTONS.MEDIUM_PRIORITY,
                callback_data=TaskPriority(
                    action=CALLBACKS.TASK_PRIORITY, priority=PRIORITY.MEDIUM.value
                ).pack(),
            ),
        ],
        [
            InlineKeyboardButton(
                text=BUTTONS.LOW_PRIORITY,
                callback_data=TaskPriority(
                    action=CALLBACKS.TASK_PRIORITY, priority=PRIORITY.LOW.value
                ).pack(),
            ),
            InlineKeyboardButton(
                text=BUTTONS.DEFAULT_PRIORITY,
                callback_data=TaskPriority(
                    action=CALLBACKS.TASK_PRIORITY, priority=PRIORITY.DEFAULT.value
                ).pack(),
            ),
        ],
        [
            InlineKeyboardButton(
                text=BUTTONS.CANCEL, callback_data=CALLBACKS.CANCEL_TASK
            ),
            InlineKeyboardButton(
                text=BUTTONS.GO_BACK, callback_data=CALLBACKS.TASK_BACK
            ),
        ],
    ]
)

confirm_task_creation_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text=BUTTONS.CREATE_TASK, callback_data=CALLBACKS.CREATE_TASK
            )
        ],
        [
            InlineKeyboardButton(
                text=BUTTONS.CANCEL, callback_data=CALLBACKS.CANCEL_TASK
            ),
            InlineKeyboardButton(
                text=BUTTONS.GO_BACK, callback_data=CALLBACKS.TASK_BACK
            ),
        ],
    ]
)


def task_pagination_kb(
    current_page: int,
    all_pages: int,
    tasks: list[TaskResponse],
    scope: str = "today",
) -> InlineKeyboardMarkup | None:
    if not tasks:
        return None

    complete_row: list[InlineKeyboardButton] = []
    for i, task in enumerate(tasks):
        page_shift = -1 if i == 0 and len(tasks) == 1 else 0
        complete_row.append(
            InlineKeyboardButton(
                text=f"✅ {i + 1}",
                callback_data=TaskComplete(
                    action=CALLBACKS.COMPLETE_TASK,
                    id=task.id,
                    current_page=max(0, current_page + page_shift),
                    scope=scope,
                ).pack(),
            ),
        )

    inline_keyboard: list[list[InlineKeyboardButton]] = [complete_row]

    if all_pages > 1:
        pagination_row = [
            InlineKeyboardButton(
                text=f"{current_page + 1}/{all_pages}",
                callback_data="noop",
            )
        ]

        if current_page > 0:
            pagination_row.insert(
                0,
                InlineKeyboardButton(
                    text="◀️ Back",
                    callback_data=TaskPagination(
                        action=CALLBACKS.TASK_PAGINATION_BACK,
                        current_page=current_page,
                        all_pages=all_pages,
                        scope=scope,
                    ).pack(),
                ),
            )

        if current_page < all_pages - 1:
            pagination_row.append(
                InlineKeyboardButton(
                    text="Next ▶️",
                    callback_data=TaskPagination(
                        action=CALLBACKS.TASK_PAGINATION_NEXT,
                        current_page=current_page,
                        all_pages=all_pages,
                        scope=scope,
                    ).pack(),
                )
            )

        inline_keyboard.append(pagination_row)

    return InlineKeyboardMarkup(inline_keyboard=inline_keyboard)
