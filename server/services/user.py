from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from app.error import TelegramAccountNotFound
from app.models.telegram_account import TelegramAccount
from app.models.user import User
from app.schemas.user import UpdateUserRequest
from repositories.user import UserRepository


class UserService:
    user_repository = UserRepository()

    async def update_user(
        self, request: UpdateUserRequest, db: AsyncSession, current_user: User
    ) -> User:

        data = request.model_dump(exclude_unset=True)

        if "email" in data:
            email = data["email"]
            user = await self.user_repository.get_user_by_email(db=db, email=email)
            if user and user.id != current_user.id:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Such email already exists.",
                )

        user = self.user_repository.update_user(db, data, current_user)

        await db.commit()

        await db.refresh(user)

        return user

    async def get_user_profile_by_telegram_account(
        self, db: AsyncSession, account: TelegramAccount
    ) -> User:
        result = await self.user_repository.get_user_by_id(db, account.user_id)

        if not result:
            raise TelegramAccountNotFound()

        return result
