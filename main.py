import os
import requests
from bs4 import BeautifulSoup
from datetime import datetime


TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]


def send_message(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    requests.post(
        url,
        data={
            "chat_id": CHAT_ID,
            "text": text
        }
    )


# šiandienos data
today = datetime.now()

date_url = today.strftime("%Y.%m.%d")

url = f"https://day.lt/diena/{date_url}"


# pasiimam puslapį
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")


# testui pasiimam visą tekstą
text = soup.get_text("\n", strip=True)


message = f"""
🌞 TESTAS

URL:
{url}

Pirmi 1000 simbolių:

{text[:1000]}
"""


send_message(message)
