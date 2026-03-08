from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from states.registration import RegisterStates
from core.api_client import api_client

router = Router()


@router.callback_query(F.data == "register")
async def start_registration(callback: CallbackQuery, state: FSMContext):
    await callback.message.answer("📧 Please enter your email address:")
    await state.set_state(RegisterStates.waiting_for_email)
    await callback.answer()


@router.message(RegisterStates.waiting_for_email)
async def process_email(message: Message, state: FSMContext):
    email = message.text.strip()
    # Basic validation
    if "@" not in email or "." not in email.split("@")[-1]:
        await message.answer("❌ That doesn't look like a valid email. Please try again:")
        return

    await state.update_data(email=email)
    await message.answer("👤 What's your name?")
    await state.set_state(RegisterStates.waiting_for_name)


@router.message(RegisterStates.waiting_for_name)
async def process_name(message: Message, state: FSMContext):
    data = await state.get_data()
    full_name = message.text.strip()

    try:
        result = await api_client.telegram_register(
            telegram_id=message.from_user.id,
            telegram_username=message.from_user.username,
            email=data["email"],
            full_name=full_name,
        )
        await state.clear()
        await message.answer(
            f"✅ Account created for *{full_name}*!\n\n"
            f"You can now start learning German 🇩🇪",
            parse_mode="Markdown",
        )
    except Exception as e:
        await state.clear()
        await message.answer(f"❌ Registration failed: {e}\n\nTry /start again.")
