from aiogram.filters.callback_data import CallbackData


class ConfirmLink(CallbackData, prefix="link"):
    action: str
    link: str


class CALLBACKS:
    PROFILE = "settings:profile"
    DISCONNECT = "settings:disconnect"
    CONFIRM_DISCONNECT = "settings:disconnect:confirm"
    BACK_TO_SETTINGS = "settings:back"
    REJECT_CONFIRM = "confirm_link_no"
    CONFIRM = "confirm"
