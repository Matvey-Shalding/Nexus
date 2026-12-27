from typing import Literal

from app.modules.bot.dependencies import bot_dependency, telegram_user_dependency
from app.modules.tasks.dependencies import task_service_dependency
from app.modules.tasks.schemas import (
    CreateTaskRequest,
    TaskPaginationResponse,
    UpdateTaskRequest,
)
from app.modules.telegram.dependencies import telegram_account_service_dependency
from app.modules.telegram.schemas import (
    AccountExistsResponse,
    ConfirmLinkRequest,
    ConfirmLinkResponse,
    ConnectAccountRequest,
)
from app.modules.users.dependencies import user_service_dependency
from app.modules.users.schemas import UserProfileResponse
from fastapi import APIRouter, Query
from starlette import status

bot_router = APIRouter(prefix="/bot", tags=["bot"], dependencies=[bot_dependency])


@bot_router.post(
    "/link", status_code=status.HTTP_200_OK, response_model=ConfirmLinkResponse
)
async def confirm_link(
    confirm_link_request: ConfirmLinkRequest,
    telegram_account_service: telegram_account_service_dependency,
):
    res = await telegram_account_service.confirm_link(
        confirm_link_request.link, confirm_link_request.telegram_user_id
    )

    return ConfirmLinkResponse(email=res)


@bot_router.post("/account", status_code=status.HTTP_200_OK)
async def connect_account(
    connect_account_request: ConnectAccountRequest,
    telegram_account_service: telegram_account_service_dependency,
):
    await telegram_account_service.connect(
        connect_account_request=connect_account_request
    )


@bot_router.get(
    "/account/{telegram_user_id}",
    status_code=status.HTTP_200_OK,
    response_model=AccountExistsResponse,
)
async def get_telegram_account_by_telegram_user_id(
    telegram_user_id: int,
    telegram_account_service: telegram_account_service_dependency,
) -> AccountExistsResponse:
    return AccountExistsResponse(
        is_connected=await telegram_account_service.check_is_connected(telegram_user_id)
    )


@bot_router.delete("/account", status_code=status.HTTP_200_OK)
async def delete_account_by_telegram_id(
    account: telegram_user_dependency,
    telegram_account_service: telegram_account_service_dependency,
):
    await telegram_account_service.delete_by_telegram_id(account.telegram_user_id)


@bot_router.get(
    "/profile", status_code=status.HTTP_200_OK, response_model=UserProfileResponse
)
async def get_user_profile(
    account: telegram_user_dependency,
    user_service: user_service_dependency,
):
    return await user_service.get_user_profile_by_telegram_account(account)


@bot_router.get(
    "/task", status_code=status.HTTP_200_OK, response_model=TaskPaginationResponse
)
async def get_tasks(
    account: telegram_user_dependency,
    task_service: task_service_dependency,
    page: int = Query(default=0, ge=0),
    limit: int = Query(default=5, ge=1, le=50),
    scope: Literal["today", "all"] = "today",
):
    tasks, total_count = await task_service.get_paginated_tasks(
        account.user_id, page, limit, today_only=(scope == "today")
    )

    return {"tasks": list(tasks), "total_count": total_count}


@bot_router.post("/task", status_code=status.HTTP_201_CREATED)
async def create_task(
    account: telegram_user_dependency,
    request: CreateTaskRequest,
    task_service: task_service_dependency,
):
    await task_service.create_task(request=request, user_id=account.user_id)


@bot_router.patch("/task/{task_id}", status_code=status.HTTP_200_OK)
async def update_task(
    task_id: int,
    account: telegram_user_dependency,
    request: UpdateTaskRequest,
    task_service: task_service_dependency,
):
    await task_service.update_task(
        task_id=task_id, request=request, user_id=account.user_id
    )
