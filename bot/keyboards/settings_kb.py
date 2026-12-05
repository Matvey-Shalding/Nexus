from aiogram.types.inline_keyboard_button import InlineKeyboardButton
from aiogram.types.inline_keyboard_markup import InlineKeyboardMarkup

from config.buttons import BUTTONS
from config.callbacks import CALLBACKS
from config.settings import config

settings_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text=BUTTONS.PROFILE,
                callback_data=CALLBACKS.PROFILE,
            )
        ],
        [
            InlineKeyboardButton(
                text=BUTTONS.DISCONNECT,
                callback_data=CALLBACKS.DISCONNECT,
            )
        ],
    ]
)


settings_disconnect_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text=BUTTONS.CONFIRM_DISCONNECT,
                callback_data=CALLBACKS.CONFIRM_DISCONNECT,
            )
        ],
        [
            InlineKeyboardButton(
                text=BUTTONS.CANCEL,
                callback_data=CALLBACKS.BACK_TO_SETTINGS,
            )
        ],
    ]
)

settings_connect_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text=BUTTONS.CONNECTION_LINK,
                url=f"{config.FRONTEND_URL}/?connect=telegram",
            )
        ]
    ]
)

back_to_settings_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text=BUTTONS.BACK_TO_SETTINGS, callback_data=CALLBACKS.BACK_TO_SETTINGS
            )
        ]
    ]
)
