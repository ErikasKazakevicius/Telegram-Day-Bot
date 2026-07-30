import os
import requests
from bs4 import BeautifulSoup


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


# TESTAVIMAS - 2026 liepos 31 diena
date_url = "2026.07.31"

url = f"https://day.lt/diena/{date_url}"


response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")


# visas puslapio tekstas testui
text = soup.get_text("\n", strip=True)


message = f"""
🌞 DAY.LT SCRAPER TESTAS

📅 Data: {date_url}

🔗 URL:
{url}

━━━━━━━━━━━━━━

{text[:1500]}
"""


send_message(message)
