import aiosqlite
import os
import logging
from datetime import datetime

DB_PATH = "data/bot.db"
logger = logging.getLogger(__name__)


async def init_db():
    """Инициализация базы данных"""
    try:
        os.makedirs("data", exist_ok=True)
        logger.info(f"Инициализация базы данных: {DB_PATH}")
        async with aiosqlite.connect(DB_PATH) as db:
            await db.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    user_id INTEGER PRIMARY KEY,
                    username TEXT,
                    first_name TEXT,
                    registered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    subscribed INTEGER DEFAULT 0
                )
            """)
            await db.commit()
            
            # Проверяем количество пользователей в базе
            async with db.execute("SELECT COUNT(*) FROM users") as cursor:
                total_users = (await cursor.fetchone())[0]
            async with db.execute("SELECT COUNT(*) FROM users WHERE subscribed = 1") as cursor:
                subscribed_users = (await cursor.fetchone())[0]
            
            logger.info(f"База данных инициализирована. Всего пользователей: {total_users}, подписанных: {subscribed_users}")
    except Exception as e:
        logger.error(f"Ошибка при инициализации базы данных: {e}", exc_info=True)
        raise


async def add_user(user_id: int, username: str = None, first_name: str = None):
    """Добавление пользователя в базу данных"""
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            await db.execute("""
                INSERT OR IGNORE INTO users (user_id, username, first_name)
                VALUES (?, ?, ?)
            """, (user_id, username, first_name))
            await db.commit()
            logger.debug(f"Пользователь {user_id} ({username or first_name}) добавлен/обновлен в базе данных")
    except Exception as e:
        logger.error(f"Ошибка при добавлении пользователя {user_id} в базу данных: {e}", exc_info=True)


async def mark_subscribed(user_id: int):
    """Отметить пользователя как подписанного"""
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            await db.execute("""
                UPDATE users SET subscribed = 1 WHERE user_id = ?
            """, (user_id,))
            await db.commit()
            logger.info(f"Пользователь {user_id} отмечен как подписанный")
    except Exception as e:
        logger.error(f"Ошибка при отметке пользователя {user_id} как подписанного: {e}", exc_info=True)


async def is_registered(user_id: int) -> bool:
    """Проверить, зарегистрирован ли пользователь"""
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute("""
            SELECT subscribed FROM users WHERE user_id = ?
        """, (user_id,)) as cursor:
            row = await cursor.fetchone()
            return row is not None and row[0] == 1


async def get_all_registered_users():
    """Получить всех зарегистрированных пользователей"""
    try:
        async with aiosqlite.connect(DB_PATH) as db:
            async with db.execute("""
                SELECT user_id FROM users WHERE subscribed = 1
            """) as cursor:
                rows = await cursor.fetchall()
                user_ids = [row[0] for row in rows]
                logger.info(f"Загружено {len(user_ids)} зарегистрированных пользователей из базы данных")
                return user_ids
    except Exception as e:
        logger.error(f"Ошибка при получении списка пользователей: {e}", exc_info=True)
        return []



