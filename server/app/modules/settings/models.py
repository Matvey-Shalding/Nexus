from typing import TYPE_CHECKING

from app.core.database import Base
from app.core.types import created_at, primary_key, updated_at
from sqlalchemy import Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from app.modules.ai.models import UserProvider
    from app.modules.users.models import User


class Settings(Base):
    __tablename__ = "user_settings"

    id: Mapped[primary_key]

    ai_enabled: Mapped[bool] = mapped_column(Boolean, default=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False
    )
    user: Mapped["User"] = relationship(back_populates="settings")

    default_user_provider_id: Mapped[int | None] = mapped_column(
        ForeignKey("user_providers.id", ondelete="SET NULL")
    )
    default_user_provider: Mapped["UserProvider | None"] = relationship()

    created_at: Mapped[created_at]

    updated_at: Mapped[updated_at]
