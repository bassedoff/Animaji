"""
Handlers для команд /faq и /help
"""

from aiogram import Router, types
from bot.texts import FAQ_TEXT, MINIAPP_UNAVAILABLE_TEXT
from bot.keyboards import create_faq_keyboard
from bot.config import Config

router = Router()


@router.message(lambda msg: msg.text in ["/faq", "/help"])
async def faq_command(message: types.Message):
    """
    Обработчик команд /faq и /help
    
    Отправляет справочное сообщение с кнопкой Mini App
    """
    keyboard = create_faq_keyboard()
    
    # Если Mini App недоступен — предупреждаем
    if not Config.is_miniapp_available():
        await message.answer(
            text=FAQ_TEXT + "\n\n" + MINIAPP_UNAVAILABLE_TEXT,
            reply_markup=keyboard
        )
    else:
        await message.answer(
            text=FAQ_TEXT,
            reply_markup=keyboard
        )
