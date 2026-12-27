from collections.abc import Sequence
from datetime import date

from app.core.error import InvalidDate, InvalidTaskId, InvalidUpdateTaskRequest
from app.modules.tasks.enums import TaskGroupBy, TaskSortBy, TaskSortOrder
from app.modules.tasks.grouping.service import group_tasks
from app.modules.tasks.mapper.task_mapping_service import map_tasks
from app.modules.tasks.models import Task
from app.modules.tasks.repository import TaskRepository
from app.modules.tasks.schemas import (
    CreateTaskRequest,
    UpdateTaskRequest,
)
from app.modules.tasks.schemas import (
    TaskGroup as TaskGroupDTO,
)
from app.modules.tasks.sorting.sort_tasks_service import sort_tasks
from app.modules.tasks.types import TaskGroup
from app.modules.users.models import User
from sqlalchemy.ext.asyncio import AsyncSession


class TaskService:
    def __init__(self, task_repository: TaskRepository, db: AsyncSession) -> None:
        self.task_repository = task_repository
        self.db = db

    def _validate_due_date(self, task_date: date | None):

        if task_date is not None and task_date < date.today():
            raise InvalidDate()

    async def create_task(self, request: CreateTaskRequest, user_id: int) -> Task:
        if request.due_date:
            self._validate_due_date(request.due_date)

        task = Task(
            title=request.title,
            due_date=request.due_date,
            priority=request.priority,
            completed=request.completed,
            user_id=user_id,
        )

        self.task_repository.add_task(task)

        await self.db.commit()

        await self.db.refresh(task)

        return task

    async def update_task(
        self,
        task_id: int,
        request: UpdateTaskRequest,
        user_id: int,
    ) -> Task:

        self._validate_due_date(request.due_date)

        validated_request = request.model_dump(exclude_unset=True)

        if not validated_request:
            raise InvalidUpdateTaskRequest()

        task = await self.task_repository.update_task(
            task_id, user_id, validated_request
        )

        if task is None:
            raise InvalidTaskId()

        await self.db.commit()

        return task

    async def delete_task(self, task_id: int, user_id: int):
        rows_affected: int = await self.task_repository.delete_task(task_id, user_id)

        if rows_affected == 0:
            raise InvalidTaskId()

        await self.db.commit()

    async def get_tasks(
        self,
        current_user: User,
        group_by: TaskGroupBy = TaskGroupBy.DEFAULT,
        sort_by: TaskSortBy = TaskSortBy.AUTO,
        sort_order: TaskSortOrder = TaskSortOrder.ASC,
    ) -> list[TaskGroupDTO]:

        tasks: list[Task] = list(await self.task_repository.get_tasks(current_user.id))

        task_groups: list[TaskGroup] = group_tasks(tasks, group_by)

        sort_tasks(task_groups, sort_by, order_by=sort_order)

        return map_tasks(task_groups)

    async def get_paginated_tasks(
        self,
        user_id: int,
        page: int,
        limit: int,
        today_only: bool = True,
    ) -> tuple[Sequence[Task], int]:
        return await self.task_repository.get_paginated_tasks(
            user_id, page, limit, today_only=today_only
        )
