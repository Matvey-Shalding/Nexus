from datetime import datetime
from typing import TYPE_CHECKING

from app.core.database import Base
from app.core.types import created_at, primary_key, updated_at
from sqlalchemy import BigInteger, DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from app.modules.users.models import User


class TelegramAccount(Base):
    __tablename__ = "telegram_accounts"

    id: Mapped[primary_key]

    telegram_user_id: Mapped[int] = mapped_column(BigInteger, unique=True)

    telegram_username: Mapped[str] = mapped_column(String(50))

    user: Mapped["User"] = relationship(back_populates="telegram_account")

    user_id: Mapped[int] = mapped_column(
        ForeignKey(column="users.id", ondelete="CASCADE"), unique=True
    )

    created_at: Mapped[created_at]

    updated_at: Mapped[updated_at]


class TelegramLink(Base):
    __tablename__ = "telegram_links"

    id: Mapped[primary_key]

    token_hash: Mapped[str] = mapped_column(String(255), unique=True)

    user: Mapped["User"] = relationship(back_populates="telegram_links")

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), index=True
    )

    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))

    used_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    created_at: Mapped[created_at]
