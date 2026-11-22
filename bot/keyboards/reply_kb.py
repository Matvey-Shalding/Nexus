from aiogram.types.keyboard_button import KeyboardButton
from aiogram.types.reply_keyboard_markup import ReplyKeyboardMarkup

from config.buttons import BUTTONS

not_connected_kb = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="🔗 Connect Nexus Account")]],
    resize_keyboard=True,
)


connected_kb = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text=BUTTONS.TODAY_TASKS),
            KeyboardButton(text=BUTTONS.ALL_TASKS),
        ],
        [KeyboardButton(text=BUTTONS.NEW_TASK), KeyboardButton(text=BUTTONS.SETTINGS)],
    ],
    resize_keyboard=True,
)
