import requests
import time
import os

BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID", "YOUR_CHAT_ID")

URLS = [
    "https://telemart.ua/ua/outlet/powersuply",
    "https://telemart.ua/ua/outlet/motherboard"
]

sent_items = set()

def send_message(text):
    requests.get(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
                 params={"chat_id": CHAT_ID, "text": text})

def check_products():
    global sent_items
    for url in URLS:
        r = requests.get(url)
        if r.status_code == 200:
            if "товар" in r.text.lower():
                if url not in sent_items:
                    send_message(f"Новые товары: {url}")
                    sent_items.add(url)

if __name__ == "__main__":
    while True:
        check_products()
        time.sleep(300)  # проверка каждые 5 минут
