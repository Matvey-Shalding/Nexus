from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from config.callbacks import CALLBACKS, ConfirmLink


def confirm_link_kb(link: str):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="Yes",
                    callback_data=ConfirmLink(action=CALLBACKS.CONFIRM, link=link).pack(),
                ),
                InlineKeyboardButton(text="No", callback_data=CALLBACKS.REJECT_CONFIRM),
            ]
        ]
    )
