import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", 0))

# Каналы
CHANNEL_MAIN = os.getenv("CHANNEL_MAIN", "https://t.me/+TYsLvdiXw-czZTky")
CHANNEL_OKSANA = os.getenv("CHANNEL_OKSANA", "https://t.me/oks_toruss")
CHANNEL_NATALIA = os.getenv("CHANNEL_NATALIA", "https://t.me/sreda_eksperta")
CHANNEL_MARIA = os.getenv("CHANNEL_MARIA", "https://t.me/prostoshevelis")

# ID каналов (нужно заполнить реальными значениями)
CHANNEL_MAIN_ID = int(os.getenv("CHANNEL_MAIN_ID", 0))
CHANNEL_OKSANA_ID = int(os.getenv("CHANNEL_OKSANA_ID", 0))
CHANNEL_NATALIA_ID = int(os.getenv("CHANNEL_NATALIA_ID", 0))
CHANNEL_MARIA_ID = int(os.getenv("CHANNEL_MARIA_ID", 0))

# Расписание эфиров (в формате: год, месяц, день, час, минута)
BROADCASTS = [
    {
        "day": 1,
        "date": "20 ноября",
        "time": "16:00 МСК",
        "speaker": "Оксана, энергопрактик",
        "title": "КАК СТАТЬ БОГАТОЙ И ПОСТРОИТЬ СЧАСТЛИВЫЕ ОТНОШЕНИЯ? НЕ ВЫБИРАЯ ЧТО-ТО ОДНО",
        "emoji": "💎",
        "channel": CHANNEL_OKSANA,
        "contact": "@OksanaToruss",
        # "reminders": {
        #     "day_before": {"date": (2025, 11, 19, 16, 0)},  # 19 ноября в 16:00
        #     "hour_before": {"date": (2025, 11, 20, 15, 0)},  # 20 ноября в 15:00
        #     "5min_before": {"date": (2025, 11, 20, 15, 55)},  # 20 ноября в 15:55
        #     "after": {"date": (2025, 11, 20, 17, 30)},  # 20 ноября в 17:30
        # }
        "reminders": {
            "day_before": {"date": (2025, 11, 14, 17, 25)},  # 19 ноября в 16:00
            "hour_before": {"date": (2025, 11, 14, 17, 26)},  # 20 ноября в 15:00
            "5min_before": {"date": (2025, 11, 14, 17, 27)},  # 20 ноября в 15:55
            "after": {"date": (2025, 11, 14, 17, 28)},  # 20 ноября в 17:30
        }
    },
    {
        "day": 2,
        "date": "21 ноября",
        "time": "16:00 МСК",
        "speaker": "Настасья, автор трансформационных практик",
        "title": "ПРИВЯЗКИ К БЫВШИМ БЛОКИРУЮТ ДЕНЬГИ И ОТНОШЕНИЯ. КАК ИХ УБРАТЬ И ВЕРНУТЬ ЭНЕРГИЮ НА РЕАЛИЗАЦИЮ ЖЕЛАЕМОГО",
        "emoji": "💔",
        "channel": CHANNEL_MAIN,
        "contact": "@runesmaster",
        "reminders": {
            "day_before": {"date": (2025, 11, 20, 18, 0)},  # 20 ноября в 18:00
            "hour_before": {"date": (2025, 11, 21, 15, 0)},  # 21 ноября в 15:00
            "5min_before": {"date": (2025, 11, 21, 15, 55)},  # 21 ноября в 15:55
            "after": {"date": (2025, 11, 21, 17, 30)},  # 21 ноября в 17:30
        }
    },
    {
        "day": 3,
        "date": "22 ноября",
        "time": "11:00 МСК",
        "speaker": "Наталья, родолог и нумеролог",
        "title": "2026 ГОД — ГОД СИЛЫ? И КАК ИСПОЛЬЗОВАТЬ ЕГО ЭНЕРГИЮ, ЧТОБЫ СТАТЬ УСПЕШНОЙ И ЛЮБИМОЙ",
        "emoji": "🌿",
        "channel": CHANNEL_NATALIA,
        "contact": "@natalia_muratowa",
        "reminders": {
            "day_before": {"date": (2025, 11, 21, 11, 0)},  # 21 ноября в 11:00
            "hour_before": {"date": (2025, 11, 22, 10, 0)},  # 22 ноября в 10:00
            "5min_before": {"date": (2025, 11, 22, 10, 55)},  # 22 ноября в 10:55
            "after": {"date": (2025, 11, 22, 12, 30)},  # 22 ноября в 12:30
        }
    },
    {
        "day": 4,
        "date": "23 ноября",
        "time": "11:00 МСК",
        "speaker": "Мария, телесный практик",
        "title": "ПОЧЕМУ НАШЕ ТЕЛО БЛОКИРУЕТ ОТНОШЕНИЯ И ДЕНЬГИ? И КАК СДЕЛАТЬ ЕГО ПОМОЩНИКОМ, А НЕ ВРАГОМ",
        "emoji": "🕊",
        "channel": CHANNEL_MARIA,
        "contact": "@majtreyamate",
        "reminders": {
            "day_before": {"date": (2025, 11, 22, 15, 0)},  # 22 ноября в 15:00
            "hour_before": {"date": (2025, 11, 23, 10, 0)},  # 23 ноября в 10:00
            "5min_before": {"date": (2025, 11, 23, 10, 55)},  # 23 ноября в 10:55
            "after": {"date": (2025, 11, 23, 12, 30)},  # 23 ноября в 12:30
        }
    },
]

# Специальные сообщения
MARATHON_END_DATE = (2025, 11, 24, 14, 0)  # 24 ноября в 14:00
RAFFLE_DATE = (2025, 11, 30, 15, 15)  # 30 ноября в 15:15



