"""
Логирование приложения
"""

import logging
from bot.config import Config


def setup_logging() -> logging.Logger:
    """
    Настройка логирования
    
    Returns:
        logging.Logger: Настроенный логгер
    """
    logger = logging.getLogger("animaji_bot")
    logger.setLevel(getattr(logging, Config.LOG_LEVEL.upper(), logging.INFO))
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.DEBUG)
    
    # Формат
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    console_handler.setFormatter(formatter)
    
    logger.addHandler(console_handler)
    
    return logger
