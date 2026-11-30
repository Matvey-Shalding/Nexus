from typing import TypedDict


class TaskData(TypedDict):
    title: str
    priority: int
    date: str | None
    active_msg_id: int | None


class CreateTaskRequest(TypedDict):
    title: str
    priority: int
    due_date: str | None
    completed: bool
