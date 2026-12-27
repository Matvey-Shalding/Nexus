from app.modules.auth.dependencies import user_dependency
from app.modules.tasks.dependencies import task_service_dependency
from app.modules.tasks.enums import TaskGroupBy, TaskSortBy, TaskSortOrder
from app.modules.tasks.schemas import (
    CreateTaskRequest,
    TaskGroup,
    TaskResponse,
    UpdateTaskRequest,
)
from fastapi import APIRouter
from starlette import status

tasks_router = APIRouter(prefix="/tasks", tags=["tasks"])


@tasks_router.post(
    "/", status_code=status.HTTP_201_CREATED, response_model=TaskResponse
)
async def create_task(
    request: CreateTaskRequest,
    current_user: user_dependency,
    task_service: task_service_dependency,
):

    return await task_service.create_task(request=request, user_id=current_user.id)


@tasks_router.patch(
    "/{task_id}", status_code=status.HTTP_200_OK, response_model=TaskResponse
)
async def update_task(
    task_id: int,
    request: UpdateTaskRequest,
    current_user: user_dependency,
    task_service: task_service_dependency,
):

    return await task_service.update_task(
        task_id=task_id, request=request, user_id=current_user.id
    )


@tasks_router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    task_id: int,
    current_user: user_dependency,
    task_service: task_service_dependency,
):

    return await task_service.delete_task(task_id=task_id, user_id=current_user.id)


@tasks_router.get("/", status_code=status.HTTP_200_OK, response_model=list[TaskGroup])
async def get_tasks(
    current_user: user_dependency,
    task_service: task_service_dependency,
    group_by: TaskGroupBy = TaskGroupBy.DEFAULT,
    sort_by: TaskSortBy = TaskSortBy.AUTO,
    sort_order: TaskSortOrder = TaskSortOrder.ASC,
) -> list[TaskGroup]:

    return await task_service.get_tasks(
        current_user=current_user,
        group_by=group_by,
        sort_by=sort_by,
        sort_order=sort_order,
    )
