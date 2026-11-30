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