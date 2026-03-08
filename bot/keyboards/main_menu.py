from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def main_menu_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="📚 Lessons", callback_data="lessons"),
            InlineKeyboardButton(text="📊 My Progress", callback_data="progress"),
        ],
        [
            InlineKeyboardButton(text="🔐 Register / Login", callback_data="register"),
        ],
    ])
