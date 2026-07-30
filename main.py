import requests
from datetime import datetime
import os


TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]


def get_day_data():

    today = datetime.now()

    date = today.strftime("%Y-%m-%d")
    date_lt = today.strftime("%Y.%m.%d")


    # -----------------
    # Saulė
    # -----------------

    try:
        sun_url = (
            f"https://api.sunrise-sunset.org/json"
            f"?lat=54.6872&lng=25.2797&formatted=0"
            f"&date={date}"
        )

        sun = requests.get(sun_url).json()["results"]

        sunrise = sun["sunrise"][11:16]
        sunset = sun["sunset"][11:16]

        sun_text = (
            f"🌅 Tekėjimas: {sunrise}\n"
            f"🌇 Leidimasis: {sunset}"
        )

    except Exception:
        sun_text = "Informacija nerasta"



    # -----------------
    # Šventės
    # -----------------

    try:

        holiday_url = (
            f"https://date.nager.at/api/v3/PublicHolidays/"
            f"{today.year}/LT"
        )

        holidays = requests.get(holiday_url).json()

        today_holidays = [
            h["localName"]
            for h in holidays
            if h["date"] == date
        ]

        if today_holidays:
            holiday_text = "\n".join(today_holidays)
        else:
            holiday_text = "Nėra"

    except Exception:
        holiday_text = "Informacija nerasta"



    # -----------------
    # Vardadieniai
    # -----------------

    try:

        vardadieniai = requests.get(
            f"https://api.abalys.lt/vardadieniai/{date}"
        ).json()

        names = vardadieniai.get("names", [])

        if names:
            names_text = ", ".join(names)
        else:
            names_text = "Nėra"

    except Exception:
        names_text = "Informacija nerasta"



    message = f"""
🌞 Labas rytas!

📅 {date_lt}

🌅 Saulė:
{sun_text}

👤 Vardadieniai:
{names_text}

🎉 Šventės:
{holiday_text}

💬 Dienos sentencija:
"Geros dienos!"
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

    response = requests.post(url, data=data)

    print(response.text)



if __name__ == "__main__":

    msg = get_day_data()

    send_message(msg)
