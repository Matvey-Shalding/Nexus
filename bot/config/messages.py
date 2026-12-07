from enum import StrEnum


class MESSAGES(StrEnum):
    CONNECT_ACCOUNT = (
        "Connect your Nexus account.\n"
        "To manage your tasks in Telegram, link your account using the button below."
    )
    NOT_CONNECTED = (
        "Your Nexus account isn't connected yet. "
        "Please connect it using the button below."
    )
    NOT_CONNECTED_TOAST = "Your Nexus account is not connected."
    SESSION_EXPIRED = (
        "Your Nexus account has been disconnected. Please reconnect to continue."
    )
    CONNECTION_CHECK_ERROR = (
        "Couldn't reach Nexus right now. Please try again in a moment."
    )
    CONNECTION_CHECK_TOAST = "Unable to reach Nexus right now."
    VERIFY_ACCOUNT_ERROR = (
        "Couldn't verify your Nexus account right now. Please try again later."
    )
    REJECTED_LINK_CONFIRMATION = "Account linking cancelled."
    SUCCESSFUL_ACCOUNT_CONNECTION = "✅ Your Nexus account is now connected."
    WELCOME_MESSAGE = "Welcome to Nexus! Use the menu below to manage your tasks."
    INVALID_LINK = (
        "This connection link is invalid or has expired. "
        "Please generate a new link in Nexus."
    )
    ALREADY_CONNECTED = "Your Telegram account is already connected to Nexus."
    CONNECT_ERROR = "Couldn't connect your account. Please try again later."

    CONFIRM_DISCONNECT = (
        "🔌 <b>Disconnect Nexus</b>\n\n"
        "Are you sure you want to disconnect your account? "
        "You won't be able to view or create tasks here until you reconnect."
    )
    SUCCESSFUL_ACCOUNT_DISCONNECTION = "✅ Your Nexus account has been disconnected."
    DISCONNECTION_NOTIFICATION = (
        "You are now disconnected. Use the button below whenever you'd like to reconnect."
    )
    DISCONNECTION_ERROR = (
        "Couldn't disconnect your account right now. Please try again."
    )
    SETTINGS_MESSAGE = "⚙️ <b>Settings</b>\n\nManage your Nexus account below."
    PROFILE_LOAD_ERROR = (
        "Couldn't load your profile right now. Please try again later."
    )

    ENTER_TITLE = "📝 Enter a title for your task:"
    ENTER_TITLE_INVALID = "Please send a text title for your task."
    ENTER_DATE = (
        "📅 Enter a due date (for example, <i>tomorrow</i>, <i>next Monday</i>, "
        "or <i>2026-12-31</i>), or choose an option below:"
    )
    ERROR_ENTERING_DATE = (
        "Couldn't understand that date. Try something like <i>tomorrow</i>, "
        "<i>Friday</i>, or <i>2026-12-31</i>, or pick an option below."
    )
    EXPIRED_DATE = (
        "Due dates cannot be in the past. Please enter a future date or pick an option below."
    )
    ENTER_PRIORITY = "🎯 Choose a priority level:"
    USE_TASK_BUTTONS = (
        "Please use the buttons above to finish creating your task, or tap Cancel."
    )
    TASK_CREATED = "✅ Task created successfully."
    TASK_CREATE_ERROR = "Couldn't create your task right now. Please try again."
    TASK_CANCELLED = "Task creation cancelled."
    NOTHING_TO_CANCEL = "No active task creation to cancel."
    PROMPT_INACTIVE = "This prompt is no longer active."

    TASK_FETCH_ERROR = "Couldn't load your tasks right now. Please try again later."
    TASK_COMPLETE_ERROR = "Couldn't update that task right now. Please try again."
    TASK_COMPLETED_TOAST = "✅ Task completed!"
    TASK_NOT_FOUND_TOAST = "This task was already completed or deleted."

    UNRECOGNIZED_MESSAGE = (
        "I didn't recognize that. Please use the menu buttons below."
    )
