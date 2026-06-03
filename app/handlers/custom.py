from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from app.keyboards.reply import barbers_keyboard

router = Router()

@router.message(Command("custom"))
async def command_custom_handler(message: Message) -> None:
    markup = barbers_keyboard(barbers=["Alex", "Adams", "Amadea"])
    await message.answer("Это кастомная функция!", reply_markup=markup)
