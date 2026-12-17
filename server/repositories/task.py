from collections.abc import Sequence
from datetime import date
from typing import Any

from app.models.task import Task
from sqlalchemy import CursorResult, delete, select, update
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql import func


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

    async def update_task(
        self,
        db: AsyncSession,
        task_id: int,
        user_id: int,
        update_task_request: dict[str, Any],
    ) -> Task | None:
        stmt = (
            update(Task)
            .where(Task.id == task_id, Task.user_id == user_id)
            .values(**update_task_request)
            .returning(Task)
        )

        return (await db.execute(stmt)).scalar_one_or_none()

    async def delete_task(self, db: AsyncSession, task_id: int, user_id: int) -> int:
        res = await db.execute(
            delete(Task).where(Task.user_id == user_id, Task.id == task_id)
        )

        if isinstance(res, CursorResult):
            return res.rowcount

        return 0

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
        conditions = [Task.user_id == user_id, Task.completed == False]

        if today_only:
            conditions.append(Task.due_date.is_not(None))
            conditions.append(Task.due_date <= date.today())

        offset_value: int = max(0, page) * limit

        tasks = (
            (
                await db.execute(
                    select(Task)
                    .where(*conditions)
                    .order_by(Task.due_date.asc().nulls_first(), Task.id)
                    .limit(limit)
                    .offset(offset_value)
                )
            )
            .scalars()
            .all()
        )

        total_count = (
            await db.execute(select(func.count()).where(*conditions))
        ).scalar_one()

        return tasks, total_count

    async def get_today_tasks(
        self, db: AsyncSession, user_id: int, page: int, limit: int
    ) -> tuple[Sequence[Task], int]:
        return await self.get_paginated_tasks(db, user_id, page, limit, today_only=True)
