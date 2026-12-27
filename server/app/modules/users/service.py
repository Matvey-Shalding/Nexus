from app.core.error import TelegramAccountNotFound
from app.modules.telegram.models import TelegramAccount
from app.modules.users.models import User
from app.modules.users.repository import UserRepository
from app.modules.users.schemas import UpdateUserRequest
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status


class UserService:
    def __init__(self, user_repository: UserRepository, db: AsyncSession) -> None:
        self.user_repository = user_repository
        self.db = db

    async def update_user(self, request: UpdateUserRequest, current_user: User) -> User:

        data = request.model_dump(exclude_unset=True)

        if "email" in data:
            email = data["email"]
            user = await self.user_repository.get_user_by_email(email=email)
            if user and user.id != current_user.id:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Such email already exists.",
                )

        user = self.user_repository.update_user(data, current_user)

        await self.db.commit()

        await self.db.refresh(user)

        return user

    async def get_user_profile_by_telegram_account(
        self, account: TelegramAccount
    ) -> User:
        result = await self.user_repository.get_user_by_id(account.user_id)

        if not result:
            raise TelegramAccountNotFound()

        return result
