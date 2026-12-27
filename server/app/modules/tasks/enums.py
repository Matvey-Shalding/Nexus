import enum
from enum import StrEnum


class TaskDefaultGroup(StrEnum):
    NO_DATE = "no_date"
    EXPIRED = "expired"
    TODAY = "today"
    TOMORROW = "tomorrow"
    THIS_WEEK = "this_week"
    NEXT_WEEK = "next_week"
    LATER = "later"
    COMPLETED = "completed"


class TaskPriorityGroup(StrEnum):
    LOW = "priority:low"
    MEDIUM = "priority:medium"
    HIGH = "priority:high"
    DEFAULT = "priority:default"
    COMPLETED = "completed"


class TaskDateGroup(StrEnum):
    NO_DATE = "no_date"
    EXPIRED = "expired"
    TODAY = "today"
    TOMORROW = "tomorrow"
    COMPLETED = "completed"


class PriorityEnum(enum.IntEnum):
    DEFAULT = 0
    LOW = 1
    MEDIUM = 2
    HIGH = 3


class TaskGroupBy(StrEnum):
    DEFAULT = "default"
    PRIORITY = "priority"
    DUE_DATE = "due_date"


class TaskSortBy(StrEnum):
    AUTO = "auto"
    TITLE = "title"
    PRIORITY = "priority"
    DUE_DATE = "due_date"
    CREATED_AT = "created_at"


class TaskSortOrder(StrEnum):
    ASC = "asc"
    DESC = "desc"
