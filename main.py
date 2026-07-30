import os
from datetime import datetime

import cloudscraper
from bs4 import BeautifulSoup
import requests


TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]


def get_day_data():

    today = datetime.now()
    date = today.strftime("%Y.%m.%d")

    url = f"https://day.lt/diena/{date}"

    scraper = cloudscraper.create_scraper()

    response = scraper.get(
        url,
        headers={
            "User-Agent": "Mozilla/5.0"
        }
    )

    print("STATUS:", response.status_code)
    print("TITLE TEST")

    soup = BeautifulSoup(response.text, "html.parser")

    print(soup.title)


    # Saulė
    sun_items = soup.select(".sun-data li")

    sun_text = "\n".join(
        x.get_text(strip=True)
        for x in sun_items
    )


    # Vardadieniai
    names = soup.select(".vardadieniai a")

    names_text = ", ".join(
        x.get_text(strip=True)
        for x in names
    )


    # Šventės
    holidays = soup.select(
        'span[title="Šios dienos šventė"]'
    )

    holiday_text = "\n".join(
        x.get_text(strip=True)
        for x in holidays
    )


    # Sentencija
    quote = soup.select_one(
        'p[title="Patarlė"]'
    )

    quote_text = ""

    if quote:
        quote_text = quote.get_text(strip=True)


    if not sun_text:
        sun_text = "Nerasta"

    if not names_text:
        names_text = "Nerasta"

    if not holiday_text:
        holiday_text = "Nerasta"

    if not quote_text:
        quote_text = "Nerasta"


    message = f"""
🌞 Labas rytas!

📅 {date}

🌅 Saulė:
{sun_text}

👤 Vardadieniai:
{names_text}

🎉 Šventės:
{holiday_text}

💬 Dienos sentencija:
"{quote_text}"
"""


    return message



def send_message(text):

    url = (
        f"https://api.telegram.org/"
        f"bot{TOKEN}/sendMessage"
    )


    data = {
        "chat_id": CHAT_ID,
        "text": text
    }


    response = requests.post(
        url,
        data=data
    )

    print(response.text)



if __name__ == "__main__":

    msg = get_day_data()

    send_message(msg)
