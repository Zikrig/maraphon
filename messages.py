from config import CHANNEL_MAIN, CHANNEL_OKSANA, CHANNEL_NATALIA, CHANNEL_MARIA

# Сообщение 1 - Приветствие
MESSAGE_WELCOME = """💥 ВЛЕТАЙ НА БЕСПЛАТНЫЙ МАРАФОН "ЛЮБОВЬ И ДЕНЬГИ"

🗓 С 20 по 23 ноября

4 дня. 4 мощных эфира. 4 ключа к изобилию и любви 💫 много призов и розыгрыш денег.



Ты постоянно выбираешь — любовь или деньги?

А что, если можно иметь всё сразу?

Каждый эфир — шаг к тому, чтобы перестать бороться за выживание и наконец начать жить в потоке.



🎁 Среди участников — розыгрыш денежных призов (10 000 / 5 000 / 3 000 ₽)

и подарков от спикеров: консультации, расклады, книги и доступы к курсам.



Чтобы участвовать и получать напоминания об эфирах 👇

Подпишись на всех спикеров и на канал марафона.



🔗 Список каналов:

– [Клуб экспертов, где пройдет марафон]({channel_main})

– [Канал Оксаны, энергопрактика]({channel_oksana})

– [Канал Натальи, родолога и нумеролога]({channel_natalia})

– [Канал Марии, телесного практика]({channel_maria})



После подписки нажми ✅ Я подписался(ась)""".format(
    channel_main=CHANNEL_MAIN,
    channel_oksana=CHANNEL_OKSANA,
    channel_natalia=CHANNEL_NATALIA,
    channel_maria=CHANNEL_MARIA
)

# Сообщение 2 - Подтверждение регистрации
MESSAGE_REGISTRATION = """🌷 Отлично! Ты зарегистрирована в марафоне «Любовь и Деньги» 💫

Уже скоро он начнётся 

Тебя ждут 4 мощных эфира крутых спикеров с 20 по 24 ноября.



Расписание эфиров: 



💎 20 ноября | 16:00 МСК

🎙 Оксана, энергопрактик

«КАК СТАТЬ БОГАТОЙ И ПОСТРОИТЬ СЧАСТЛИВЫЕ ОТНОШЕНИЯ? НЕ ВЫБИРАЯ ЧТО-ТО ОДНО»



Канал спикера: {channel_oksana}

Написать в личку спикеру: @OksanaToruss





💔 21 ноября | 16:00 МСК

🎙 Настасья, автор трансформационных практик

«ПРИВЯЗКИ К БЫВШИМ БЛОКИРУЮТ ДЕНЬГИ И ОТНОШЕНИЯ. КАК ИХ УБРАТЬ И ВЕРНУТЬ ЭНЕРГИЮ НА РЕАЛИЗАЦИЮ ЖЕЛАЕМОГО»





🌿 22 ноября | 11:00 МСК

🎙 Наталья, родолог и нумеролог

«2026 ГОД — ГОД СИЛЫ? И КАК ИСПОЛЬЗОВАТЬ ЕГО ЭНЕРГИЮ, ЧТОБЫ СТАТЬ УСПЕШНОЙ И ЛЮБИМОЙ»



Канал спикера: {channel_natalia}

Написать в личку спикеру: @natalia_muratowa



🕊 23 ноября | 11:00 МСК

🎙 Мария, телесный практик

«ПОЧЕМУ НАШЕ ТЕЛО БЛОКИРУЕТ ОТНОШЕНИЯ И ДЕНЬГИ? И КАК СДЕЛАТЬ ЕГО ПОМОЩНИКОМ, А НЕ ВРАГОМ»



Канал спикера: {channel_maria}

Написать в личку спикеру: @majtreyamate



🫂Также, чтобы не забыть про эфиры, ты получишь напоминания о каждом эфире.



💞 Делись ссылкой с подругами — ведь чем нас больше, тем мощнее энергия любви и изобилия!



⚠️ Чтобы участвовать в розыгрыше денежных призов, оставайся подписанной на всех спикеров до 30 ноября,

когда состоится розыгрыш 🎁



🎯 Для участия в подарках от спикеров:

– смотри эфир,

– узнай слово-код из эфира,

– и напиши его спикеру в личные сообщения.""".format(
    channel_oksana=CHANNEL_OKSANA,
    channel_natalia=CHANNEL_NATALIA,
    channel_maria=CHANNEL_MARIA
)


def get_day_before_message(broadcast):
    """Сообщение за сутки до эфира"""
    if broadcast["day"] == 1:
        return """Завтра стартует первый день марафона!



«{title}»



{emoji} {date} | {time}

🎙 {speaker}



На эфире мы узнаем: 

✨ Почему Женщины часто несут установку: «или любовь, или деньги»;

✨ почему энергия любви и денег — одно и то же,

✨ как не "сливать" партнёра и доход одновременно,

✨ и как запустить в жизнь изобилие — без потери чувств.



После эфира ты почувствуешь, что можешь иметь всё.



На эфире можно выиграть подарки от спикера. 



Канал спикера: {channel}

Написать в личку спикеру: {contact}



Эфир будет проходить в зум, ссылка на эфир появится тут и на канале: 



{channel_main}""".format(
            title=broadcast["title"],
            emoji=broadcast["emoji"],
            date=broadcast["date"],
            time=broadcast["time"],
            speaker=broadcast["speaker"],
            channel=broadcast["channel"],
            contact=broadcast["contact"],
            channel_main=CHANNEL_MAIN
        )
    elif broadcast["day"] == 2:
        return """Завтра второй день марафона!



Смотри мощный эфир с Настасьей, автором трансформационных практик



{emoji} {date} | {time}



«{title}»



Прошлое управляет твоей энергией — пока ты его не отпустишь.



🔥 Практика на обрезание энергетических привязок,

💫 освобождение личной силы,

💖 возвращение ресурса в тело.



После эфира ты почувствуешь лёгкость и вдохновение.



На эфире можно выиграть подарки от спикера. 



Эфир будет проходить в зум, ссылка на эфир появится тут и на канале: 

{channel_main}""".format(
            emoji=broadcast["emoji"],
            date=broadcast["date"],
            time=broadcast["time"],
            title=broadcast["title"],
            channel_main=CHANNEL_MAIN
        )
    elif broadcast["day"] == 3:
        return """Завтра на третьем дне марафона!



{emoji} {date} | {time}



🎙 {speaker}

«{title}»



🔢 что несёт новый нумерологический цикл,

🌙 какие врождённые способности "включатся" в 2026,

💔 какие страхи и родовые сценарии могут забрать силу — и как их обойти.



И, конечно, в эфире пройдет розыгрыш призов от спикера! 



Канал спикера: {channel}

Написать в личку спикеру: {contact}



Эфир будет проходить в зум, ссылка на эфир появится тут и на канале: 

{channel_main}""".format(
            emoji=broadcast["emoji"],
            date=broadcast["date"],
            time=broadcast["time"],
            speaker=broadcast["speaker"],
            title=broadcast["title"],
            channel=broadcast["channel"],
            contact=broadcast["contact"],
            channel_main=CHANNEL_MAIN
        )
    elif broadcast["day"] == 4:
        return """Завтра завершающий день марафона!  



{emoji} {date} | {time}

🎙 {speaker}

«{title}»



💆‍♀️ Где в теле живут страхи и обиды,

💃 как через дыхание вернуть живость,

💎 почему расслабленное тело притягивает любовь и деньги.



Канал спикера: {channel}

Написать в личку спикеру: {contact}""".format(
            emoji=broadcast["emoji"],
            date=broadcast["date"],
            time=broadcast["time"],
            speaker=broadcast["speaker"],
            title=broadcast["title"],
            channel=broadcast["channel"],
            contact=broadcast["contact"]
        )


def get_hour_before_message(broadcast):
    """Сообщение за час до эфира"""
    if broadcast["day"] == 1:
        return """Уже через час ждём тебя в эфире! 



{emoji} {date} | {time}

🎙 {speaker}

«{title}»



Выигрывай призы от спикера!""".format(
            emoji=broadcast["emoji"],
            date=broadcast["date"],
            time=broadcast["time"],
            speaker=broadcast["speaker"],
            title=broadcast["title"]
        )
    elif broadcast["day"] == 2:
        return """Не пропусти, эфир 2 дня марафона начнется уже ЧЕРЕЗ час! 



{emoji} {date} | {time}



«{title}»



Ждём тебя!""".format(
            emoji=broadcast["emoji"],
            date=broadcast["date"],
            time=broadcast["time"],
            title=broadcast["title"]
        )
    elif broadcast["day"] == 3:
        return """Остался всего час до эфира! 



{emoji} {date} | {time}

🎙 {speaker}

«{title}»



Ждём именно тебя!""".format(
            emoji=broadcast["emoji"],
            date=broadcast["date"],
            time=broadcast["time"],
            speaker=broadcast["speaker"],
            title=broadcast["title"]
        )
    elif broadcast["day"] == 4:
        return """Через 60 минут начнется эфир! 



{emoji} {date} | {time}

🎙 {speaker}

«{title}»



Приходи!""".format(
            emoji=broadcast["emoji"],
            date=broadcast["date"],
            time=broadcast["time"],
            speaker=broadcast["speaker"],
            title=broadcast["title"]
        )


def get_5min_before_message(broadcast):
    """Сообщение за 5 минут до эфира"""
    return """Ждём тебя в эфире! 

«{title}»

Начинаем через 5 минут

А пока переходи по ссылке …""".format(
        title=broadcast["title"]
    )


def get_after_broadcast_message(broadcast):
    """Сообщение после эфира"""
    if broadcast["day"] == 1:
        return """Это был мощный эфир! Запись эфира появится на канале: 

{channel_main}



Участвуй в розыгрыше от спикера: 

Посмотри эфир в течение суток и напиши Оксане слово-код из эфира, чтобы выиграть расклад по Таро.



Канал спикера: {channel}

Написать в личку спикеру: {contact}""".format(
            channel_main=CHANNEL_MAIN,
            channel=broadcast["channel"],
            contact=broadcast["contact"]
        )
    elif broadcast["day"] == 2:
        return """Это был невероятный эфир! Спасибо всем кто был! Запись эфира появится на канале: 

{channel_main}



Участвуй в розыгрыше от спикера: 

Посмотри эфир в течение суток и напиши Настасье слово-код из эфира, чтобы участвовать в розыгрыше одной из книг, которая поможет убрать привязки от бывшего и расклад на отношения. 



Написать в личку спикеру: {contact}""".format(
            channel_main=CHANNEL_MAIN,
            contact=broadcast["contact"]
        )
    elif broadcast["day"] == 3:
        return """Вот это был глубокий эфир! Запись эфира появится на канале: 

{channel_main}



Участвуй в розыгрыше от спикера: 

Посмотри эфир в течение суток и напиши Наталье слово-код из эфира, чтобы выиграть подарок от спикера.



Канал спикера: {channel}

Написать в личку спикеру: {contact}""".format(
            channel_main=CHANNEL_MAIN,
            channel=broadcast["channel"],
            contact=broadcast["contact"]
        )
    elif broadcast["day"] == 4:
        return """Спасибо всем за эфир, это был чудесный! Запись эфира появится на канале: 

{channel_main}



Участвуй в розыгрыше от спикера: 

Посмотри эфир в течение суток и напиши Марии слово-код из эфира, чтобы выиграть подарок от спикера.



Канал спикера: {channel}

Написать в личку спикеру: {contact}""".format(
            channel_main=CHANNEL_MAIN,
            channel=broadcast["channel"],
            contact=broadcast["contact"]
        )


def get_next_broadcast_announcement(broadcast):
    """Анонс следующего эфира после завершения текущего"""
    if broadcast["day"] == 2:
        return """Завтра второй день марафона!



Смотри мощный эфир с Настасьей, автором трансформационных практик



{emoji} {date} | {time}



«{title}»



Прошлое управляет твоей энергией — пока ты его не отпустишь.



🔥 Практика на обрезание энергетических привязок,

💫 освобождение личной силы,

💖 возвращение ресурса в тело.



После эфира ты почувствуешь лёгкость и вдохновение.



На эфире можно выиграть подарки от спикера. 



Эфир будет проходить в зум, ссылка на эфир появится тут и на канале: 

{channel_main}""".format(
            emoji=broadcast["emoji"],
            date=broadcast["date"],
            time=broadcast["time"],
            title=broadcast["title"],
            channel_main=CHANNEL_MAIN
        )
    elif broadcast["day"] == 3:
        return """Завтра на третьем дне марафона!



{emoji} {date} | {time}



🎙 {speaker}

«{title}»



🔢 что несёт новый нумерологический цикл,

🌙 какие врождённые способности "включатся" в 2026,

💔 какие страхи и родовые сценарии могут забрать силу — и как их обойти.



И, конечно, в эфире пройдет розыгрыш призов от спикера! 



Канал спикера: {channel}

Написать в личку спикеру: {contact}



Эфир будет проходить в зум, ссылка на эфир появится тут и на канале: 

{channel_main}""".format(
            emoji=broadcast["emoji"],
            date=broadcast["date"],
            time=broadcast["time"],
            speaker=broadcast["speaker"],
            title=broadcast["title"],
            channel=broadcast["channel"],
            contact=broadcast["contact"],
            channel_main=CHANNEL_MAIN
        )
    elif broadcast["day"] == 4:
        return """Завтра завершающий день марафона!  



{emoji} {date} | {time}

🎙 {speaker}

«{title}»



💆‍♀️ Где в теле живут страхи и обиды,

💃 как через дыхание вернуть живость,

💎 почему расслабленное тело притягивает любовь и деньги.



Канал спикера: {channel}

Написать в личку спикеру: {contact}""".format(
            emoji=broadcast["emoji"],
            date=broadcast["date"],
            time=broadcast["time"],
            speaker=broadcast["speaker"],
            title=broadcast["title"],
            channel=broadcast["channel"],
            contact=broadcast["contact"]
        )
    return None


# Сообщение о завершении марафона
MESSAGE_MARATHON_END = """🌸 Марафон завершён, эфиры можно посмотреть в записи на канале: {channel_main}



Но РОЗЫГРЫШ ещё впереди!

Оставайся подписанной до 30 ноября, чтобы не потерять шанс выиграть денежные призы 10.000/5.000/3.000 💰""".format(
    channel_main=CHANNEL_MAIN
)

# Сообщение о розыгрыше
MESSAGE_RAFFLE = """🎉 Розыгрыш призов



🥇 10 000 ₽ — [имя/ник]

🥈 5 000 ₽ — [имя/ник]

🥉 3 000 ₽ — [имя/ник]

 • подарки от спикеров 🎁



Спасибо всем участникам за энергию и вовлечённость!

До встречи на новых марафонах 💫



Написать организаторам обратную связь и связаться в случае выигрыша: @runesmaster"""

