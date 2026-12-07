from typing import Literal

from fastapi import APIRouter, Query
from starlette import status

from app.deps import db_dependency
from app.error import AuthError
from app.schemas.task import (
    CreateTaskRequest,
    TaskPaginationResponse,
    UpdateTaskRequest,
)
from app.schemas.telegram_account import (
    AccountExistsResponse,
    ConfirmLinkRequest,
    ConfirmLinkResponse,
    ConnectAccountRequest,
)
from app.schemas.user import UserProfile
from dependencies.bot import bot_dependency, telegram_user_dependency
from repositories.user import UserRepository
from services.task.task_service import TaskRepository, TaskService
from services.telegram.account import TelegramAccountService
from services.user import UserService

bot_router = APIRouter(prefix="/bot", tags=["bot"], dependencies=[bot_dependency])

telegram_account_service = TelegramAccountService()

user_service = UserService()

user_repository = UserRepository()

task_service = TaskService()

task_repository = TaskRepository()


@bot_router.post(
    "/link", status_code=status.HTTP_200_OK, response_model=ConfirmLinkResponse
)
async def confirm_link(db: db_dependency, confirm_link_request: ConfirmLinkRequest):
    res = await telegram_account_service.confirm_link(
        db, confirm_link_request.link, confirm_link_request.telegram_user_id
    )

    return ConfirmLinkResponse(email=res)


@bot_router.post("/account", status_code=status.HTTP_200_OK)
async def connect_account(
    db: db_dependency,
    connect_account_request: ConnectAccountRequest,
):
    await telegram_account_service.connect(
        connect_account_request=connect_account_request, db=db
    )


@bot_router.get(
    "/account/{telegram_user_id}",
    status_code=status.HTTP_200_OK,
    response_model=AccountExistsResponse,
)
async def get_telegram_account_by_telegram_user_id(
    db: db_dependency, telegram_user_id: int
) -> AccountExistsResponse:
    return AccountExistsResponse(
        is_connected=bool(
            await telegram_account_service.get_by_telegram_user_id(db, telegram_user_id)
        )
    )


@bot_router.delete("/account", status_code=status.HTTP_200_OK)
async def delete_account_by_telegram_id(
    db: db_dependency, account: telegram_user_dependency
):
    await telegram_account_service.delete_by_telegram_id(db, account.telegram_user_id)


@bot_router.get("/profile", status_code=status.HTTP_200_OK, response_model=UserProfile)
async def get_user_profile(db: db_dependency, account: telegram_user_dependency):
    return await user_service.get_user_profile_by_telegram_account(db, account)


@bot_router.get(
    "/task", status_code=status.HTTP_200_OK, response_model=TaskPaginationResponse
)
async def get_tasks(
    db: db_dependency,
    account: telegram_user_dependency,
    page: int = Query(default=0, ge=0),
    limit: int = Query(default=5, ge=1, le=50),
    scope: Literal["today", "all"] = "today",
):
    tasks, total_count = await task_repository.get_paginated_tasks(
        db, account.user_id, page, limit, today_only=(scope == "today")
    )

    return {"tasks": list(tasks), "total_count": total_count}


@bot_router.post("/task", status_code=status.HTTP_201_CREATED)
async def create_task(
    db: db_dependency,
    account: telegram_user_dependency,
    request: CreateTaskRequest,
):
    user = await user_repository.get_user_by_id(db, account.user_id)

    if not user:
        raise AuthError()

    await task_service.create_task(request=request, db=db, current_user=user)


@bot_router.patch("/task/{task_id}", status_code=status.HTTP_200_OK)
async def update_task(
    task_id: int,
    db: db_dependency,
    account: telegram_user_dependency,
    request: UpdateTaskRequest,
):
    user = await user_repository.get_user_by_id(db, account.user_id)

    if not user:
        raise AuthError()

    await task_service.update_task(
        task_id=task_id, request=request, db=db, current_user=user
    )
