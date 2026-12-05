from httpx import AsyncClient
from pydantic import TypeAdapter

from config.settings import config
from schemas.task import (
    CreateTaskRequest,
    TaskData,
    TaskPaginationResponse,
    TaskResponse,
    UpdateTaskRequest,
)


class TasksAPI:
    client: AsyncClient

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    async def create(self, task: TaskData, telegram_user_id: int) -> None:
        create_task_request = CreateTaskRequest(
            title=task["title"],
            priority=task["priority"],
            due_date=task["date"],
            completed=False,
        )

        # think of logic how to parse date

        await self.client.post(
            url="/task",
            headers={"user-id": str(telegram_user_id)},
            json=create_task_request.model_dump(mode="json"),
        )

    async def get(self, telegram_user_id: int, page: int = 0) -> TaskPaginationResponse:
        task_list_adapter = TypeAdapter(TaskPaginationResponse)
        params = {"page": page, "limit": config.TASKS_PER_PAGE}
        response = await self.client.get(
            url="/task", headers={"user-id": str(telegram_user_id)}, params=params
        )
        return task_list_adapter.validate_python(response.json())

    async def complete_task(self, telegram_user_id: int, task_id: int):
        await self.client.patch(
            url=f"/task/{task_id}",
            headers={"user-id": str(telegram_user_id)},
            json={"completed": True},
        )
