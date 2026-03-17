"""
Фабрики клавиатур
"""

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from bot.texts import BTN_OPEN_MINIAPP
from bot.config import Config


def create_miniapp_keyboard() -> InlineKeyboardMarkup:
    """
    Создание inline-клавиатуры с кнопкой открытия Mini App
    
    Returns:
        InlineKeyboardMarkup: Клавиатура с кнопкой Mini App или без неё
    """
    keyboard = InlineKeyboardMarkup(inline_keyboard=[])
    
    if Config.is_miniapp_available():
        keyboard.inline_keyboard.append([
            InlineKeyboardButton(
                text=BTN_OPEN_MINIAPP,
                web_app=WebAppInfo(url=Config.MINIAPP_URL)
            )
        ])
    
    return keyboard


def create_faq_keyboard() -> InlineKeyboardMarkup:
    """
    Создание клавиатуры для FAQ (с кнопкой Mini App)
    
    Returns:
        InlineKeyboardMarkup: Клавиатура для FAQ
    """
    return create_miniapp_keyboard()
