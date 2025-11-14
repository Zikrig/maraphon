import asyncio
import logging
from datetime import datetime
from aiogram import Bot
from aiogram.exceptions import TelegramNetworkError, TelegramRetryAfter, TelegramAPIError
from config import BROADCASTS, MARATHON_END_DATE, RAFFLE_DATE, CHANNEL_MAIN
from messages import (
    get_day_before_message,
    get_hour_before_message,
    get_5min_before_message,
    get_after_broadcast_message,
    get_next_broadcast_announcement,
    MESSAGE_MARATHON_END,
    MESSAGE_RAFFLE
)
from database import get_all_registered_users

logger = logging.getLogger(__name__)


async def safe_send_message(bot: Bot, chat_id: int, text: str, max_retries: int = 3):
    """Безопасная отправка сообщения с повторными попытками при сетевых ошибках"""
    for attempt in range(max_retries):
        try:
            # Отправляем без парсинга Markdown, чтобы избежать ошибок парсинга
            # Используем пустую строку для явного отключения парсинга
            await bot.send_message(chat_id=chat_id, text=text, parse_mode="")
            return True
        except TelegramRetryAfter as e:
            # Если превышен лимит - ждем указанное время
            wait_time = e.retry_after
            logger.warning(f"Превышен лимит запросов для {chat_id}. Ожидание {wait_time} секунд...")
            await asyncio.sleep(wait_time)
            continue
        except TelegramNetworkError as e:
            # Сетевые ошибки - повторяем с задержкой
            if attempt < max_retries - 1:
                wait_time = (attempt + 1) * 2  # Экспоненциальная задержка: 2, 4, 6 секунд
                logger.warning(f"Сетевая ошибка при отправке сообщения пользователю {chat_id} (попытка {attempt + 1}/{max_retries}): {e}. Повтор через {wait_time} сек.")
                await asyncio.sleep(wait_time)
                continue
            else:
                logger.error(f"Не удалось отправить сообщение пользователю {chat_id} после {max_retries} попыток: {e}")
                return False
        except TelegramAPIError as e:
            # API ошибки (например, пользователь заблокировал бота) - не повторяем
            logger.error(f"API ошибка при отправке сообщения пользователю {chat_id}: {e}")
            return False
        except Exception as e:
            logger.error(f"Неожиданная ошибка при отправке сообщения пользователю {chat_id}: {e}")
            return False
    return False


async def check_and_send_reminders(bot: Bot):
    """Проверка и отправка напоминаний"""
    now = datetime.now()
    current_time = (now.year, now.month, now.day, now.hour, now.minute)
    
    users = await get_all_registered_users()
    
    if not users:
        logger.debug("Нет зарегистрированных пользователей для рассылки")
        return
    
    logger.info(f"Проверка напоминаний. Текущее время: {current_time}, зарегистрированных пользователей: {len(users)}")
    
    # Проверка напоминаний для каждого эфира
    for broadcast in BROADCASTS:
        reminders = broadcast["reminders"]
        
        # За сутки до эфира
        if current_time == reminders["day_before"]["date"]:
            message = get_day_before_message(broadcast)
            logger.info(f"Отправка напоминания 'за сутки до эфира' для эфира {broadcast['day']}")
            for user_id in users:
                await safe_send_message(bot, user_id, message)
                await asyncio.sleep(0.05)  # Защита от флуд-лимита
        
        # За час до эфира
        if current_time == reminders["hour_before"]["date"]:
            message = get_hour_before_message(broadcast)
            logger.info(f"Отправка напоминания 'за час до эфира' для эфира {broadcast['day']}")
            for user_id in users:
                await safe_send_message(bot, user_id, message)
                await asyncio.sleep(0.05)
        
        # За 5 минут до эфира
        if current_time == reminders["5min_before"]["date"]:
            message = get_5min_before_message(broadcast)
            logger.info(f"Отправка напоминания 'за 5 минут до эфира' для эфира {broadcast['day']}")
            for user_id in users:
                await safe_send_message(bot, user_id, message)
                await asyncio.sleep(0.05)
        
        # После эфира
        if current_time == reminders["after"]["date"]:
            message = get_after_broadcast_message(broadcast)
            logger.info(f"Отправка сообщения 'после эфира' для эфира {broadcast['day']}")
            for user_id in users:
                await safe_send_message(bot, user_id, message)
                await asyncio.sleep(0.05)
            
            # Отправка анонса следующего эфира (если есть)
            if broadcast["day"] < len(BROADCASTS):
                next_broadcast = BROADCASTS[broadcast["day"]]  # Индекс = день (day начинается с 1, массив с 0)
                next_message = get_next_broadcast_announcement(next_broadcast)
                if next_message:
                    await asyncio.sleep(1)  # Небольшая задержка между сообщениями
                    logger.info(f"Отправка анонса следующего эфира (день {next_broadcast['day']})")
                    for user_id in users:
                        await safe_send_message(bot, user_id, next_message)
                        await asyncio.sleep(0.05)
    
    # Сообщение о завершении марафона
    if current_time == MARATHON_END_DATE:
        logger.info("Отправка сообщения о завершении марафона")
        for user_id in users:
            await safe_send_message(bot, user_id, MESSAGE_MARATHON_END)
            await asyncio.sleep(0.05)
    
    # Сообщение о розыгрыше
    if current_time == RAFFLE_DATE:
        logger.info("Отправка сообщения о розыгрыше")
        for user_id in users:
            await safe_send_message(bot, user_id, MESSAGE_RAFFLE)
            await asyncio.sleep(0.05)


async def scheduler_loop(bot: Bot):
    """Основной цикл планировщика"""
    while True:
        try:
            await check_and_send_reminders(bot)
        except Exception as e:
            logger.error(f"Ошибка в планировщике: {e}", exc_info=True)
        
        # Проверяем каждую минуту
        await asyncio.sleep(60)

