from datetime import date
from typing import Annotated

from app.enums.priority import PriorityEnum
from pydantic import BaseModel, ConfigDict, Field, field_validator

title_type = Annotated[str, Field(min_length=2, max_length=256)]


class CreateTaskRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    title: title_type

    due_date: date | None

    priority: PriorityEnum

    completed: bool


class UpdateTaskRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    title: title_type | None = None

    due_date: date | None = None

    priority: PriorityEnum | None = None

    completed: bool | None = None

    @field_validator("title", "priority", "completed")
    @classmethod
    def reject_explicit_none(cls, v: str | None) -> str | None:
        if v is None:
            raise ValueError()

        return v


class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int

    title: title_type

    due_date: date | None

    priority: PriorityEnum

    completed: bool


class TaskPaginationResponse(BaseModel):
    tasks: list[TaskResponse]
    total_count: int


class TaskGroupCreationDefaults(BaseModel):
    due_date: date | None = None

    priority: PriorityEnum | None = None


class TaskGroupCreationOptions(BaseModel):
    enabled: bool

    defaults: TaskGroupCreationDefaults | None = None


class TaskGroup(BaseModel):
    id: str

    title: title_type

    tasks: list[TaskResponse]

    creation: TaskGroupCreationOptions
