"""
Handler для команды /start
"""

from aiogram import Router, types
from bot.texts import WELCOME_TEXT
from bot.keyboards import create_miniapp_keyboard

router = Router()


@router.message(lambda msg: msg.text == "/start")
async def start_command(message: types.Message):
    """
    Обработчик команды /start
    
    Отправляет приветственное сообщение с кнопкой Mini App
    """
    keyboard = create_miniapp_keyboard()
    
    await message.answer(
        text=WELCOME_TEXT,
        reply_markup=keyboard
    )
