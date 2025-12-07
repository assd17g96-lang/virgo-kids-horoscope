import os
import logging
from datetime import date
import random
from aiogram import Bot
from aiogram.client.default import DefaultBotProperties
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import asyncio

# === Настройки ===
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")  # Пример: "-1001234567890"

# Простые детские гороскопы для Девы (можно расширить!)
HOROSCOPES = [
    "Сегодня тебе повезёт найти интересную книжку или игрушку! Помогай друзьям — они это ценят.",
    "Ты очень внимательный — это твоя суперсила! Используй её, чтобы сделать что-то полезное.",
    "Сегодня отличный день, чтобы нарисовать что-то красивое или собрать пазл. Терпение — твой друг!",
    "Не забудь похвалить себя за маленькие успехи. Ты молодец, даже если сегодня был трудный день!",
    "Попробуй научить друга чему-то новому — Дева умеет объяснять лучше всех!",
    "Ты умеешь замечать детали, которые другие пропускают. Это круто! Используй этот дар сегодня.",
    "Сегодня звёзды советуют тебе улыбаться чаще — твоя улыбка дарит радость другим!",
]

def get_horoscope():
    # Привязка к дате — чтобы каждый день был один и тот же гороскоп
    random.seed(date.today().toordinal())
    return random.choice(HORSCOPES)

async def send_horoscope():
    bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
    text = "✨ <b>Гороскоп для маленькой Девы на сегодня:</b>\n\n" + get_horoscope()
    try:
        await bot.send_message(chat_id=CHANNEL_ID, text=text)
        print("✅ Гороскоп опубликован!")
    except Exception as e:
        print("❌ Ошибка:", e)
    finally:
        await bot.session.close()

async def main():
    scheduler = AsyncIOScheduler()
    # Публиковать каждый день в 08:00 по UTC (это 11:00 по Москве)
    scheduler.add_job(send_horoscope, "cron", hour=8, minute=0)
    scheduler.start()
    print("🕗 Бот запущен. Гороскоп будет публиковаться ежедневно в 08:00 UTC.")
    
    # Чтобы скрипт не завершался
    while True:
        await asyncio.sleep(3600)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())