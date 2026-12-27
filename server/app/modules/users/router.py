from app.modules.auth.dependencies import user_dependency
from app.modules.users.dependencies import user_service_dependency
from app.modules.users.models import User
from app.modules.users.schemas import UpdateUserRequest, UserResponse
from fastapi import APIRouter
from starlette import status

users_router = APIRouter(prefix="/users", tags=["users"])


@users_router.get("/me", status_code=status.HTTP_200_OK, response_model=UserResponse)
async def me(user: user_dependency) -> User:
    return user


@users_router.patch("/me", status_code=status.HTTP_200_OK, response_model=UserResponse)
async def update_me(
    request: UpdateUserRequest,
    current_user: user_dependency,
    user_service: user_service_dependency,
) -> User:

    return await user_service.update_user(request=request, current_user=current_user)
