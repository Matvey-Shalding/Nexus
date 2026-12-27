from typing import Annotated

from app.core.dependencies import db_dependency
from app.modules.tasks.repository import TaskRepository
from app.modules.tasks.service import TaskService
from fastapi import Depends


def get_task_repository(db: db_dependency) -> TaskRepository:
    return TaskRepository(db)


task_repository_dependency = Annotated[TaskRepository, Depends(get_task_repository)]


def get_task_service(
    task_repository: task_repository_dependency, db: db_dependency
) -> TaskService:
    return TaskService(task_repository, db)


task_service_dependency = Annotated[TaskService, Depends(get_task_service)]
