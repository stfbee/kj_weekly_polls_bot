import os
from datetime import datetime, timedelta
import telebot

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = int(os.getenv("TELEGRAM_CHAT_ID"))

bot = telebot.TeleBot(TOKEN)

def get_next_weekend_string():
    today = datetime.now()
    # Во вторник (1) до СБ осталось 4 дня, до ВС — 5 дней
    sat = today + timedelta(days=(5 - today.weekday()))
    sun = today + timedelta(days=(6 - today.weekday()))
    
    return f"{sat.strftime('%d.%m')}-{sun.strftime('%d.%m')}"

if __name__ == "__main__":
    weekend_dates = get_next_weekend_string()
    question = f"Планируете выезд на выходные {weekend_dates}?"
    options = ["Могу на трену в сб", "могу на трену в вс", "Еще не знаю"]
    
    bot.send_poll(CHAT_ID, question, options, is_anonymous=False)
    print(f"Опрос на {weekend_dates} успешно отправлен.")
  
