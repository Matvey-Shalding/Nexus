from datetime import date
from typing import TYPE_CHECKING

from app.database import Base
from app.enums.priority import PriorityEnum
from app.types.sqlalchemy import created_at, primary_key, updated_at
from sqlalchemy import (
    CheckConstraint,
    ForeignKey,
    Index,
    Integer,
    String,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from app.models.user import User


class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[primary_key]

    title: Mapped[str] = mapped_column(String(256))

    due_date: Mapped[date | None]

    priority: Mapped[PriorityEnum] = mapped_column(
        Integer,
        default=PriorityEnum.DEFAULT,
    )

    completed: Mapped[bool] = mapped_column(default=False)

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))

    user: Mapped["User"] = relationship(back_populates="tasks")

    created_at: Mapped[created_at]

    updated_at: Mapped[updated_at]

    __table_args__ = (
        CheckConstraint(
            "priority IN (0,1,2,3)",
            name="ck_task_priority",
        ),
        Index("tasks_index", "user_id", "completed", "due_date"),
    )
