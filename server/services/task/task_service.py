from datetime import date

from app.enums.task import TaskGroupBy, TaskSortBy, TaskSortOrder
from app.error import InvalidDate, InvalidTaskId, InvalidUpdateTaskRequest
from app.models.task import Task
from app.models.user import User
from app.schemas.task import (
    CreateTaskRequest,
    UpdateTaskRequest,
)
from app.schemas.task import (
    TaskGroup as TaskGroupDTO,
)
from app.types.task import TaskGroup
from repositories.task import TaskRepository
from services.task.task_grouping.service import group_tasks
from services.task.task_mapper.task_mapping_service import map_tasks
from services.task.task_sorting.sort_tasks_service import sort_tasks
from sqlalchemy.ext.asyncio import AsyncSession


class TaskService:
    task_repository = TaskRepository()

    def _validate_due_date(self, task_date: date | None):

        if task_date is not None and task_date < date.today():
            raise InvalidDate()

    async def create_task(
        self, request: CreateTaskRequest, db: AsyncSession, user_id: int
    ) -> Task:
        if request.due_date:
            self._validate_due_date(request.due_date)

        task = Task(
            title=request.title,
            due_date=request.due_date,
            priority=request.priority,
            completed=request.completed,
            user_id=user_id,
        )

        self.task_repository.add_task(db, task)

        await db.commit()

        await db.refresh(task)

        return task

    async def update_task(
        self,
        task_id: int,
        request: UpdateTaskRequest,
        db: AsyncSession,
        user_id: int,
    ) -> Task:

        self._validate_due_date(request.due_date)

        validated_request = request.model_dump(exclude_unset=True)

        if not validated_request:
            raise InvalidUpdateTaskRequest()

        task = await self.task_repository.update_task(
            db, task_id, user_id, validated_request
        )

        if task is None:
            raise InvalidTaskId()

        await db.commit()

        return task

    async def delete_task(self, db: AsyncSession, task_id: int, user_id: int):
        rows_affected: int = await self.task_repository.delete_task(
            db, task_id, user_id
        )

        if rows_affected == 0:
            raise InvalidTaskId()

        await db.commit()

    async def get_tasks(
        self,
        db: AsyncSession,
        current_user: User,
        group_by: TaskGroupBy = TaskGroupBy.DEFAULT,
        sort_by: TaskSortBy = TaskSortBy.AUTO,
        sort_order: TaskSortOrder = TaskSortOrder.ASC,
    ) -> list[TaskGroupDTO]:

        tasks: list[Task] = list(
            await self.task_repository.get_tasks(db, current_user.id)
        )

        task_groups: list[TaskGroup] = group_tasks(tasks, group_by)

        sort_tasks(task_groups, sort_by, order_by=sort_order)

        return map_tasks(task_groups)
