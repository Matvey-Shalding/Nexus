from datetime import UTC, datetime

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.telegram_account import TelegramAccount
from app.models.telegram_link import TelegramLink


class TelegramAccountRepository:
    async def connect(
        self,
        db: AsyncSession,
        user_id: int,
        telegram_user_id: int,
        telegram_username: str,
        link: TelegramLink,
    ):

        account_model = TelegramAccount(
            telegram_user_id=telegram_user_id,
            user_id=user_id,
            telegram_username=telegram_username,
        )

        db.add(account_model)

        link.used_at = datetime.now(UTC)

    async def get_by_user_id(
        self, db: AsyncSession, user_id: int
    ) -> TelegramAccount | None:
        res = await db.execute(
            select(TelegramAccount).where(TelegramAccount.user_id == user_id)
        )

        return res.scalar_one_or_none()

    async def get_by_telegram_user_id(
        self, db: AsyncSession, telegram_user_id: int
    ) -> TelegramAccount | None:
        res = (
            await db.execute(
                select(TelegramAccount).where(
                    TelegramAccount.telegram_user_id == telegram_user_id
                )
            )
        ).scalar_one_or_none()

        return res

    async def delete_account_by_user_id(self, db: AsyncSession, user_id: int):

        await db.execute(
            delete(TelegramAccount).where(TelegramAccount.user_id == user_id)
        )

    async def delete_by_telegram_id(self, db: AsyncSession, telegram_id: int):

        await db.execute(
            delete(TelegramAccount).where(
                TelegramAccount.telegram_user_id == telegram_id
            )
        )
