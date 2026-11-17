import hashlib
import secrets
from datetime import UTC, datetime

from sqlalchemy.ext.asyncio import AsyncSession

from app.config import settings
from app.error import ExpiredTelegramLink, InvalidTelegramLink, UsedTelegramLink
from app.models.telegram_link import TelegramLink
from app.models.user import User
from repositories.telegram.link import LinkRepository


class LinkService:
    link_repository = LinkRepository()

    def _generate(self) -> str:
        return secrets.token_urlsafe(32)

    def _hash_telegram_link(self, link: str) -> str:
        return hashlib.sha256(link.encode()).hexdigest()

    async def get(self, user: User, db: AsyncSession) -> str:

        raw_token = self._generate()

        hashed_token = self._hash_telegram_link(raw_token)

        await self.link_repository.create(db, user.id, hashed_token)

        await db.commit()

        return f"https://t.me/{settings.TELEGRAM_BOT_NAME}?start={raw_token}"

    async def verify(self, link: str, db: AsyncSession) -> TelegramLink:
        hashed_link = self._hash_telegram_link(link)

        db_link = await self.link_repository.get(db=db, hashed_link=hashed_link)

        if not db_link:
            raise InvalidTelegramLink()

        if db_link.used_at is not None:
            raise UsedTelegramLink()

        if db_link.expires_at < datetime.now(UTC):
            raise ExpiredTelegramLink()

        return db_link
