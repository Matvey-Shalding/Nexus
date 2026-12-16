from typing import TYPE_CHECKING

from app.database import Base
from app.types.sqlalchemy import created_at, primary_key
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from app.models.user_provider import UserProvider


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
