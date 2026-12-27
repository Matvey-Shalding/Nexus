import hashlib
import secrets
from datetime import UTC, datetime

from app.core.config import settings
from app.core.error import (
    ExpiredTelegramLink,
    InvalidTelegramLink,
    TelegramAccountAlreadyConnected,
    UsedTelegramLink,
)
from app.modules.telegram.models import TelegramAccount, TelegramLink
from app.modules.telegram.repository import LinkRepository, TelegramAccountRepository
from app.modules.telegram.schemas import ConnectAccountRequest
from app.modules.users.models import User
from app.modules.users.repository import UserRepository
from sqlalchemy import exists, select
from sqlalchemy.ext.asyncio import AsyncSession


class LinkService:
    def __init__(
        self,
        link_repository: LinkRepository,
        account_repository: TelegramAccountRepository,
        db: AsyncSession,
    ) -> None:
        self.link_repository = link_repository
        self.account_repository = account_repository
        self.db = db

    def _generate(self) -> str:
        return secrets.token_urlsafe(32)

    def _hash_telegram_link(self, link: str) -> str:
        return hashlib.sha256(link.encode()).hexdigest()

    async def get(self, user: User) -> str:

        raw_token = self._generate()

        hashed_token = self._hash_telegram_link(raw_token)

        await self.link_repository.create(user.id, hashed_token)

        await self.db.commit()

        return f"https://t.me/{settings.TELEGRAM_BOT_NAME}?start={raw_token}"

    async def verify(self, link: str, telegram_user_id: int) -> TelegramLink:
        hashed_link = self._hash_telegram_link(link)

        db_link = await self.link_repository.get(hashed_link=hashed_link)

        if not db_link:
            raise InvalidTelegramLink()

        if db_link.used_at is not None:
            raise UsedTelegramLink()

        if db_link.expires_at < datetime.now(UTC):
            raise ExpiredTelegramLink()

        existing_account = await self.account_repository.get_by_user_id(db_link.user_id)

        if existing_account:
            raise TelegramAccountAlreadyConnected()

        existing_telegram_account = (
            await self.account_repository.get_by_telegram_user_id(telegram_user_id)
        )

        if existing_telegram_account:
            raise TelegramAccountAlreadyConnected()

        return db_link


class TelegramAccountService:
    def __init__(
        self,
        link_service: LinkService,
        account_repository: TelegramAccountRepository,
        user_repository: UserRepository,
        db: AsyncSession,
    ) -> None:
        self.link_service = link_service
        self.account_repository = account_repository
        self.user_repository = user_repository
        self.db = db

    async def confirm_link(self, link: str, telegram_user_id: int) -> str:
        db_link = await self.link_service.verify(link, telegram_user_id)

        user = await self.user_repository.get_user_by_id(db_link.user_id)

        if not user:
            raise InvalidTelegramLink()

        return user.email

    async def connect(
        self,
        connect_account_request: ConnectAccountRequest,
    ):

        telegram_user_id, link, telegram_username = (
            connect_account_request.model_dump().values()
        )

        db_link = await self.link_service.verify(link, telegram_user_id)
        await self.account_repository.connect(
            user_id=db_link.user_id,
            telegram_user_id=telegram_user_id,
            link=db_link,
            telegram_username=telegram_username,
        )

        await self.db.commit()

    async def get_by_user_id(self, current_user: User) -> TelegramAccount | None:

        return await self.account_repository.get_by_user_id(current_user.id)

    async def delete_by_user_id(self, current_user: User):
        await self.account_repository.delete_account_by_user_id(current_user.id)

        await self.db.commit()

    async def delete_by_telegram_id(self, telegram_user_id: int):
        await self.account_repository.delete_by_telegram_id(telegram_user_id)

        await self.db.commit()

    async def get_by_telegram_user_id(self, telegram_user_id: int):
        return await self.account_repository.get_by_telegram_user_id(telegram_user_id)

    async def check_is_connected(self, telegram_user_id: int) -> bool:
        stmt = select(
            exists().where(TelegramAccount.telegram_user_id == telegram_user_id)
        )

        return bool(await self.db.scalar(stmt))
