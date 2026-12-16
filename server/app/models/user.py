from app.database import Base
from app.models.settings import Settings
from app.models.telegram_account import TelegramAccount
from app.models.user_provider import UserProvider
from app.types.sqlalchemy import created_at, primary_key, updated_at
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .refresh_token import RefreshToken
from .task import Task
from .telegram_link import TelegramLink


class User(Base):
    __tablename__: str = "users"

    id: Mapped[primary_key]

    name: Mapped[str] = mapped_column(String(50))

    email: Mapped[str] = mapped_column(String(50), unique=True)

    refresh_token: Mapped["RefreshToken"] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )

    telegram_links: Mapped[list["TelegramLink"]] = relationship(
        back_populates="user", cascade="all, delete-orphan", passive_deletes=True
    )

    telegram_account: Mapped["TelegramAccount | None"] = relationship(
        back_populates="user", cascade="all, delete-orphan", passive_deletes=True
    )

    tasks: Mapped[list["Task"]] = relationship(
        back_populates="user", cascade="all, delete-orphan", passive_deletes=True
    )

    ai_providers: Mapped[list["UserProvider"]] = relationship(
        back_populates="user", cascade="all, delete-orphan", passive_deletes=True
    )

    settings: Mapped["Settings"] = relationship(
        back_populates="user", cascade="all, delete-orphan", passive_deletes=True
    )

    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)

    created_at: Mapped[created_at]

    updated_at: Mapped[updated_at]
