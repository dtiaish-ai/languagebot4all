from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from keyboards.main_menu import main_menu_kb

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "👋 Welcome to *language4all* — your personal German tutor!\n\n"
        "Choose what you'd like to do:",
        parse_mode="Markdown",
        reply_markup=main_menu_kb(),
    )
