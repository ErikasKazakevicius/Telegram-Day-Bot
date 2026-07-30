import os
import requests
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


today = datetime.now().strftime("%Y-%m-%d")


message = f"""
🌞 Labas rytas!

📅 {today}

🤖 DeiliukasBot veikia!
"""

send_message(message)
