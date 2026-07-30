import requests
from bs4 import BeautifulSoup
from datetime import datetime
import os


TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]


def get_day_data():

    today = datetime.now()

    date = today.strftime("%Y.%m.%d")

    url = f"https://day.lt/diena/{date}"

    response = requests.get(
        url,
        headers={
            "User-Agent": "Mozilla/5.0"
        }
    )

    soup = BeautifulSoup(response.text, "html.parser")

    # DEBUG
    print("HTML TEST:")
    print(response.text[:500])

    print("SUN:", soup.select_one(".sun-data"))
    print("NAMES:", soup.select(".vardadieniai a"))
    print("HOLIDAYS:", soup.select('span[title="Šios dienos šventė"]'))
    print("QUOTE:", soup.select_one('p[title="Patarlė"]'))


    # Saulė
    sun = soup.select_one(".sun-data ul")
    sun_text = ""

    if sun:
        sun_text = "\n".join(
            li.text.strip()
            for li in sun.find_all("li")
        )


    # Vardadieniai
    names = soup.select(".vardadieniai a")

    names_text = ", ".join(
        name.text.strip()
        for name in names
    )


    # Šventės
    holidays = soup.select(
        'span[title="Šios dienos šventė"]'
    )

    holiday_text = "\n".join(
        h.text.strip()
        for h in holidays
    )


    # Sentencija
    quote = soup.select_one(
        'p[title="Patarlė"]'
    )

    quote_text = quote.text.strip() if quote else ""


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

    requests.post(url, data=data)



if __name__ == "__main__":

    msg = get_day_data()

    send_message(msg)
