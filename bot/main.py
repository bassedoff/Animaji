"""
Точка входа приложения
Запуск бота с настройкой роутеров и menu button
"""

import asyncio
from aiogram import Bot, Dispatcher
from bot.config import Config
from bot.logging_config import setup_logging
from bot.handlers.start_handler import router as start_router
from bot.handlers.faq_handler import router as faq_router


async def set_menu_button(bot: Bot):
    """
    Установка кнопки Menu для открытия Mini App из меню бота
    
    Если MINIAPP_URL не задан — кнопка не устанавливается
    """
    if not Config.is_miniapp_available():
        return
    
    try:
        from aiogram.types import MenuButtonWebApp, WebAppInfo
        
        await bot.set_chat_menu_button(
            menu_button=MenuButtonWebApp(
                text="🚀 Открыть Mini App",
                web_app=WebAppInfo(url=Config.MINIAPP_URL)
            )
        )
    except Exception as e:
        # Если не получилось установить — не критично
        pass


async def main():
    """Основная функция запуска бота"""
    
    # Настройка логирования
    logger = setup_logging()
    
    # Валидация конфигурации
    if not Config.validate():
        logger.error("Конфигурация не прошла валидацию. Запуск отменён.")
        return
    
    logger.info("✅ Конфигурация загружена успешно")
    
    # Создание бота и диспетчера
    bot = Bot(token=Config.BOT_TOKEN)
    dp = Dispatcher()
    
    # Регистрация роутеров
    dp.include_router(start_router)
    dp.include_router(faq_router)
    
    # Установка menu button
    await set_menu_button(bot)
    logger.info("🔘 Menu button установлен")
    
    # Запуск polling
    logger.info("🤖 Бот запущен и готов к работе...")
    
    try:
        await dp.start_polling(bot)
    except KeyboardInterrupt:
        logger.info("👋 Бот остановлен пользователем")
    finally:
        await bot.session_close()
        logger.info("🔒 Сессия бота закрыта")


if __name__ == "__main__":
    asyncio.run(main())
