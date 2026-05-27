import os
import json
import urllib.request
from datetime import datetime, timedelta

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def send_poll():
    weekend_dates = get_next_weekend_string()
    question = f"Выходные {weekend_dates}"
    options = ["Могу на трену в сб", "могу на трену в вс", "точно не смогу", "Еще не знаю"]
    
    url = f"https://telegram.org{TOKEN}/sendPoll"
    payload = {
        "chat_id": CHAT_ID,
        "question": question,
        "options": json.dumps(options),
        "is_anonymous": False
    }
    
    req = urllib.request.Request(
        url, 
        data=json.dumps(payload).encode('utf-8'), 
        headers={'Content-Type': 'application/json'}
    )
    
    with urllib.request.urlopen(req) as response:
        if response.status == 200:
            print(f"Опрос на {weekend_dates} успешно отправлен!")

if __name__ == "__main__":
    send_poll()


def get_next_weekend_string():
    today = datetime.now()
    # Во вторник (1) до СБ осталось 4 дня, до ВС — 5 дней
    sat = today + timedelta(days=(5 - today.weekday()))
    sun = today + timedelta(days=(6 - today.weekday()))
    
    return f"{sat.strftime('%d.%m')}-{sun.strftime('%d.%m')}"
