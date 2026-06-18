from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from app.keyboards.reply import start_menu_keyboard

router = Router()

@router.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.answer(
        text="Добро пожаловать в бот для бронирования записей!",
        reply_markup=start_menu_keyboard()
    )
