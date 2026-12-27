from app.modules.tasks.schemas import (
    TaskGroup as TaskGroupDTO,
)
from app.modules.tasks.schemas import (
    TaskGroupCreationOptions,
    TaskResponse,
)
from app.modules.tasks.types import TaskGroup


def map_tasks(task_groups: list[TaskGroup]) -> list[TaskGroupDTO]:

    result: list[TaskGroupDTO] = []

    for task_group in task_groups:
        tasks = [TaskResponse.model_validate(task) for task in task_group["tasks"]]

        result.append(
            TaskGroupDTO(
                id=task_group["id"],
                title=task_group["title"],
                tasks=tasks,
                creation=TaskGroupCreationOptions.model_validate(
                    task_group["creation"]
                ),
            )
        )

    return result
