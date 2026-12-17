from datetime import datetime
from typing import TYPE_CHECKING

from app.database import Base
from app.types.sqlalchemy import created_at, primary_key
from sqlalchemy import DateTime, ForeignKey, String

if TYPE_CHECKING:
    from app.models.user import User

from sqlalchemy.orm import Mapped, mapped_column, relationship


class RefreshToken(Base):
    __tablename__ = "refresh_tokens"

    id: Mapped[primary_key]

    user: Mapped["User"] = relationship(back_populates="refresh_token")

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), unique=True
    )

    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))

    token_hash: Mapped[str] = mapped_column(String(255), unique=True)

    created_at: Mapped[created_at]
