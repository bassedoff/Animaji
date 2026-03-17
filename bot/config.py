"""
Конфигурация приложения
Загрузка переменных окружения и валидация
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Загружаем .env файл
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


class Config:
    """Конфигурация приложения"""
    
    # Обязательные переменные
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    MINIAPP_URL = os.getenv("MINIAPP_URL")
    
    # Опциональные
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    
    @classmethod
    def validate(cls) -> bool:
        """
        Валидация обязательных переменных окружения
        
        Returns:
            bool: True если все обязательные переменные заданы
        """
        errors = []
        
        if not cls.BOT_TOKEN:
            errors.append("BOT_TOKEN не задан в .env")
        
        if not cls.MINIAPP_URL:
            errors.append("MINIAPP_URL не задан в .env")
        
        if errors:
            for error in errors:
                print(f"❌ Ошибка конфигурации: {error}")
            return False
        
        return True
    
    @classmethod
    def is_miniapp_available(cls) -> bool:
        """
        Проверка доступности Mini App
        
        Returns:
            bool: True если MINIAPP_URL задан
        """
        return bool(cls.MINIAPP_URL)
