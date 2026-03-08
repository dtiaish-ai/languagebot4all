from aiogram import Router, F
from aiogram.types import CallbackQuery

from core.api_client import api_client

router = Router()


@router.callback_query(F.data == "lessons")
async def show_lessons(callback: CallbackQuery):
    try:
        lessons = await api_client.get_lessons(language="de")
        if not lessons:
            await callback.message.answer("No lessons available yet. Check back soon!")
            return

        text = "📚 *Available German Lessons:*\n\n"
        for lesson in lessons:
            text += f"• *{lesson['level']}* — {lesson['title']}\n"

        await callback.message.answer(text, parse_mode="Markdown")
    except Exception:
        await callback.message.answer("Could not load lessons. Please try again later.")
    finally:
        await callback.answer()
