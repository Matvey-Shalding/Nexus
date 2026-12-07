from collections.abc import Sequence
from datetime import date
from typing import Any

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql import func

from app.models.task import Task


class TaskRepository:
    def add_task(self, db: AsyncSession, task: Task) -> Task:
        db.add(task)
        return task

    async def get_task_by_id(
        self, db: AsyncSession, task_id: int, user_id: int
    ) -> Task | None:
        res = await db.execute(
            select(Task).where(Task.id == task_id).where(Task.user_id == user_id)
        )

        return res.scalar_one_or_none()

    def update_task(self, task: Task, update_task_request: dict[str, Any]):
        print(update_task_request.items())
        for key, values in update_task_request.items():
            setattr(task, key, values)

        return task

    async def delete_task(self, db: AsyncSession, task: Task):
        await db.delete(task)

    async def get_tasks(self, db: AsyncSession, user_id: int):
        return (
            (await db.execute(select(Task).where(Task.user_id == user_id)))
            .scalars()
            .all()
        )

    async def get_paginated_tasks(
        self,
        db: AsyncSession,
        user_id: int,
        page: int,
        limit: int,
        today_only: bool = True,
    ) -> tuple[Sequence[Task], int]:
        offset_value: int = max(0, page) * limit

        filters = (
            select(Task)
            .where(Task.user_id == user_id)
            .where(Task.completed == False)
        )

        if today_only:
            filters = filters.where(Task.due_date.is_not(None)).where(
                Task.due_date <= date.today()
            )

        tasks = (
            (
                await db.execute(
                    filters.order_by(
                        Task.due_date.asc().nulls_last(),
                        Task.priority.desc(),
                        Task.id.asc(),
                    )
                    .limit(limit)
                    .offset(offset_value)
                )
            )
            .scalars()
            .all()
        )

        count_stmt = select(func.count()).select_from(filters.subquery())
        total_count = (await db.execute(count_stmt)).scalar_one()

        return tasks, total_count

    async def get_today_tasks(
        self, db: AsyncSession, user_id: int, page: int, limit: int
    ) -> tuple[Sequence[Task], int]:
        return await self.get_paginated_tasks(
            db, user_id, page, limit, today_only=True
        )
