from typing import TYPE_CHECKING

from app.core.database import Base
from app.core.types import created_at, primary_key
from sqlalchemy import ForeignKey, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from app.modules.users.models import User


class AI_Provider(Base):
    __tablename__ = "ai_providers"

    id: Mapped[primary_key]

    name: Mapped[str] = mapped_column(String(50))

    slug: Mapped[str] = mapped_column(String(50), unique=True)

    description: Mapped[str] = mapped_column(String(255))

    icon_path: Mapped[str] = mapped_column(String(255))

    default_model: Mapped[str | None] = mapped_column(String(50))

    user_providers: Mapped[list["UserProvider"]] = relationship(
        back_populates="provider",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )

    requires_api_key: Mapped[bool] = mapped_column(default=True)
    requires_base_url: Mapped[bool] = mapped_column(default=False)
    requires_model_name: Mapped[bool] = mapped_column(default=False)

    created_at: Mapped[created_at]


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
