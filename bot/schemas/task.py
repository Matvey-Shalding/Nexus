import enum
from datetime import date
from typing import TypedDict

from pydantic import BaseModel, ConfigDict


class PriorityEnum(enum.IntEnum):
    DEFAULT = 0
    LOW = 1
    MEDIUM = 2
    HIGH = 3


class TaskData(TypedDict):
    title: str
    priority: int
    date: str | None
    active_msg_id: int | None


class CreateTaskRequest(BaseModel):
    title: str
    priority: int
    due_date: str | None
    completed: bool


class UpdateTaskRequest(BaseModel):
    title: str | None = None

    due_date: date | None = None

    priority: int | None = None

    completed: bool | None = None


class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int

    title: str

    due_date: date | None

    priority: PriorityEnum

    completed: bool


class TaskPaginationResponse(BaseModel):
    tasks: list[TaskResponse]
    total_count: int
