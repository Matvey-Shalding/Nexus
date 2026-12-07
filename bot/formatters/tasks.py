from typing import Literal

from aiogram import html

from schemas.task import PriorityEnum, TaskResponse

PRIORITY_ICONS: dict[PriorityEnum, str] = {
    PriorityEnum.DEFAULT: "⚪",
    PriorityEnum.LOW: "🟢",
    PriorityEnum.MEDIUM: "🟡",
    PriorityEnum.HIGH: "🔴",
}


def format_tasks_message(
    tasks: list[TaskResponse],
    scope: Literal["today", "all"] = "today",
) -> str:
    """Format a list of TaskResponse models into an HTML-safe Telegram message."""
    if not tasks:
        if scope == "today":
            return "🎉 <b>All caught up!</b>\nNo tasks due today."
        return "📭 <b>No open tasks found.</b>"

    header = "📋 <b>Today's Tasks</b>" if scope == "today" else "🗂️ <b>All Open Tasks</b>"
    lines: list[str] = [f"{header}\n"]

    for i, task in enumerate(tasks, start=1):
        priority_icon = PRIORITY_ICONS.get(task.priority, "⚪")
        due_str = (
            f" · 📅 <i>{task.due_date.strftime('%b %d, %Y')}</i>"
            if task.due_date
            else ""
        )
        lines.append(f"{i}. {priority_icon} {html.quote(task.title)}{due_str}")

    return "\n".join(lines)
