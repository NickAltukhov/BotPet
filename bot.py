import os
from pathlib import Path
from dotenv import load_dotenv
import telebot

load_dotenv(Path(__file__).parent / ".env")
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

# Импортируем роутер ПОСЛЕ создания bot
from handlers.router import register_handlers
register_handlers(bot)

try:
    print("Бот запущен...")
    bot.polling(none_stop=True, interval=1, timeout=20)

except KeyboardInterrupt:
    print("Бот остановлен вручную")

except Exception as e:
    print("Ошибка:", e)
