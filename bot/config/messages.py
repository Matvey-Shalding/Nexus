from enum import StrEnum


class MESSAGES(StrEnum):
    CONNECT_ACCOUNT = "Connect your Nexus account.\nTo use Nexus through Telegram, you first need to link your account"
    REJECTED_LINK_CONFIRMATION = "Link confirmation rejected"
    SUCCESSFUL_ACCOUNT_CONNECTION = (
        "Your Nexus account has been successfully connected."
    )
    WELCOME_MESSAGE = "Welcome to nexus!"
    CONFIRM_DISCONNECT = "🔌 Disconnect Nexus\nAre you sure you want to disconnect your account? Telegram features that require a linked Nexus account will stop working."
    SUCCESSFUL_ACCOUNT_DISCONNECTION = "Account successfully disconnected."
    DISCONNECTION_NOTIFICATION = "You are now disconnected."
    DISCONNECTION_ERROR = (
        "Something went wrong while disconnecting your account. Please try again."
    )
    SETTINGS_MESSAGE = "⚙️ Settings\n\nManage your Nexus account.\nChoose an option:"
    ENTER_TITLE = "Enter title"
    ENTER_DATE = "Enter date"
    ERROR_ENTERING_DATE = "I'm unable to parse this date. Try again"
    EXPIRED_DATE="You can't enter expired dates"
    ENTER_PRIORITY = "Choose the priority"
    SUCCESSFUL_DATE_UPDATE = "Date was successfully written"
