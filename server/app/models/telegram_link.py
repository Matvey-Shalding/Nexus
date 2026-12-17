from datetime import datetime
from typing import TYPE_CHECKING

from app.database import Base
from app.types.sqlalchemy import created_at, primary_key
from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from app.models.user import User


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
