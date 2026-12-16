from typing import TYPE_CHECKING

from app.database import Base
from app.types.sqlalchemy import created_at, primary_key
from sqlalchemy import BigInteger, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from app.models.user import User


class TelegramAccount(Base):
    __tablename__ = "telegram_accounts"

    id: Mapped[primary_key]

    telegram_user_id: Mapped[int] = mapped_column(BigInteger, unique=True)

    telegram_username: Mapped[str] = mapped_column(String(50), unique=True)

    user: Mapped["User"] = relationship(back_populates="telegram_account")

    user_id: Mapped[int] = mapped_column(
        ForeignKey(column="users.id", ondelete="CASCADE"), unique=True, nullable=False
    )

    created_at: Mapped[created_at]
