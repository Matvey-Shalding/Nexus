from app.error import (
    InvalidTelegramLink,
)
from app.models.telegram_account import TelegramAccount
from app.models.user import User
from app.schemas.telegram_account import ConnectAccountRequest
from repositories.telegram.account import TelegramAccountRepository
from repositories.user import UserRepository
from services.telegram.link import LinkService
from sqlalchemy import exists, select
from sqlalchemy.ext.asyncio import AsyncSession


class TelegramAccountService:
    link_service = LinkService()

    account_repository = TelegramAccountRepository()

    user_repository = UserRepository()

    async def confirm_link(
        self, db: AsyncSession, link: str, telegram_user_id: int
    ) -> str:
        db_link = await self.link_service.verify(link, db, telegram_user_id)

        user = await self.user_repository.get_user_by_id(db, db_link.user_id)

        if not user:
            raise InvalidTelegramLink()

        return user.email

    async def connect(
        self,
        db: AsyncSession,
        connect_account_request: ConnectAccountRequest,
    ):

        telegram_user_id, link, telegram_username = (
            connect_account_request.model_dump().values()
        )

        db_link = await self.link_service.verify(link, db, telegram_user_id)
        await self.account_repository.connect(
            db=db,
            user_id=db_link.user_id,
            telegram_user_id=telegram_user_id,
            link=db_link,
            telegram_username=telegram_username,
        )

        await db.commit()

    async def get_by_user_id(
        self, db: AsyncSession, current_user: User
    ) -> TelegramAccount | None:

        return await self.account_repository.get_by_user_id(db, current_user.id)

    async def delete_by_user_id(self, db: AsyncSession, current_user: User):
        await self.account_repository.delete_account_by_user_id(db, current_user.id)

        await db.commit()

    async def delete_by_telegram_id(self, db: AsyncSession, telegram_user_id: int):
        await self.account_repository.delete_by_telegram_id(db, telegram_user_id)

        await db.commit()

    async def get_by_telegram_user_id(self, db: AsyncSession, telegram_user_id: int):
        return await self.account_repository.get_by_telegram_user_id(
            db, telegram_user_id
        )

    async def check_is_connected(self, db: AsyncSession, telegram_user_id: int) -> bool:
        stmt = select(
            exists().where(TelegramAccount.telegram_user_id == telegram_user_id)
        )

        return bool(await db.scalar(stmt))
