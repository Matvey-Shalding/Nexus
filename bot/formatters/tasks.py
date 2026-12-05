from aiogram import html

from schemas.task import PriorityEnum, TaskResponse

PRIORITY_ICONS: dict[PriorityEnum, str] = {
    PriorityEnum.DEFAULT: "⚪",
    PriorityEnum.LOW: "🟢",
    PriorityEnum.MEDIUM: "🟡",
    PriorityEnum.HIGH: "🔴",
}


def format_tasks_message(tasks: list[TaskResponse]) -> str:
    """Formats a list of TaskResponse models into an HTML-safe Telegram message."""
    if not tasks:
        return "📭 <b>No tasks found.</b>"

    lines: list[str] = ["📋 <b>Your Tasks:</b>\n"]

    for i in range(len(tasks)):
        task = tasks[i]
        # 1. Status & Priority indicators
        priority_icon = PRIORITY_ICONS.get(task.priority, "⚪")

        # 3. Format the due date if present
        due_str = (
            f" | 📅 <i>{task.due_date.strftime('%b %d, %Y')}</i>"
            if task.due_date
            else ""
        )

        # 4. Assemble the line
        lines.append(
            f"{i + 1}.{priority_icon} <b>#{task.id}</b> {html.quote(task.title)}{due_str}"
        )

    return "\n".join(lines)
