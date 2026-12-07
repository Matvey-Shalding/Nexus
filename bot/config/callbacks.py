from aiogram.filters.callback_data import CallbackData


class ConfirmLink(CallbackData, prefix="link"):
    action: str
    link: str


class TaskDate(CallbackData, prefix="task_date"):
    action: str
    date: str | None


class TaskPriority(CallbackData, prefix="task_priority"):
    action: str
    priority: int


class TaskPagination(CallbackData, prefix="task_pagination"):
    action: str
    current_page: int
    all_pages: int
    scope: str = "today"


class TaskComplete(CallbackData, prefix="task_complete"):
    action: str
    id: int
    current_page: int
    scope: str = "today"


class CALLBACKS:
    PROFILE = "settings:profile"
    DISCONNECT = "settings:disconnect"
    CONFIRM_DISCONNECT = "settings:disconnect:confirm"
    BACK_TO_SETTINGS = "settings:back"
    REJECT_CONFIRM = "confirm_link_no"
    CONFIRM = "confirm"
    CANCEL_TASK = "task:cancel"
    TASK_DATE = "task-date"
    TASK_PRIORITY = "task-priority"
    TASK_BACK = "task:back"
    CREATE_TASK = "task:create"
    TASK_PAGINATION_BACK = "task-pagination-back"
    TASK_PAGINATION_NEXT = "task-pagination-next"
    COMPLETE_TASK = "task-complete"
