from typing import TYPE_CHECKING

from app.database import Base
from app.types.sqlalchemy import created_at, primary_key
from sqlalchemy import ForeignKey, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from app.models.ai_provider import AI_Provider
    from app.models.user import User


class UserProvider(Base):
    __tablename__ = "user_providers"
    __table_args__ = (
        UniqueConstraint("user_id", "provider_id", name="user_provider_constraint"),
    )

    id: Mapped[primary_key]

    encrypted_api_key: Mapped[str | None] = mapped_column(Text)
    base_url: Mapped[str | None] = mapped_column(String(255))
    model: Mapped[str | None] = mapped_column(String(255))

    key_hint: Mapped[str | None] = mapped_column(String(16))

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))

    user: Mapped["User"] = relationship(back_populates="ai_providers")

    provider_id: Mapped[int] = mapped_column(
        ForeignKey("ai_providers.id", ondelete="CASCADE")
    )
    provider: Mapped["AI_Provider"] = relationship(
        back_populates="user_providers",
    )

    created_at: Mapped[created_at]
