from datetime import date

from httpx import AsyncClient

from schemas.task import CreateTaskRequest, TaskData


class TasksAPI:
    client: AsyncClient

    def __init__(self, client: AsyncClient) -> None:
        self.client = client

    async def create(self, task: TaskData, telegram_user_id: int) -> None:

        create_task_request = CreateTaskRequest(
            title=task.get("title"),
            priority=task.get("priority"),
            due_date=task.get("date"),
            completed=False,
        )

        await self.client.post(
            url="/task",
            headers={"user-id": str(telegram_user_id)},
            json=create_task_request,
        )
