from typing import Annotated

from app.core.dependencies import db_dependency
from app.modules.users.repository import UserRepository
from app.modules.users.service import UserService
from fastapi import Depends


def get_user_repository(db: db_dependency) -> UserRepository:
    return UserRepository(db)


user_repository_dependency = Annotated[UserRepository, Depends(get_user_repository)]


def get_user_service(
    user_repository: user_repository_dependency, db: db_dependency
) -> UserService:
    return UserService(user_repository, db)


user_service_dependency = Annotated[UserService, Depends(get_user_service)]
