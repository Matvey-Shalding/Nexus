from typing import Annotated

from app.core.dependencies import db_dependency
from app.core.security import http_bearer
from app.modules.auth.repository import RefreshTokenRepository
from app.modules.auth.service import AuthService
from app.modules.users.dependencies import user_repository_dependency
from app.modules.users.models import User
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials
from starlette import status


def get_refresh_token_repository(db: db_dependency) -> RefreshTokenRepository:
    return RefreshTokenRepository(db)


refresh_token_repository_dependency = Annotated[
    RefreshTokenRepository, Depends(get_refresh_token_repository)
]


def get_auth_service(
    user_repository: user_repository_dependency,
    refresh_token_repository: refresh_token_repository_dependency,
    db: db_dependency,
) -> AuthService:
    return AuthService(user_repository, refresh_token_repository, db)


auth_service_dependency = Annotated[AuthService, Depends(get_auth_service)]


async def get_current_user(
    auth_service: auth_service_dependency,
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(http_bearer)],
) -> User:

    token = credentials.credentials

    user = await auth_service.get_user_by_token(token)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate user.",
        )

    return user


user_dependency = Annotated[User, Depends(get_current_user)]
