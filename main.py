import requests
from datetime import datetime
import os


TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]


def get_day_data():

    today = datetime.now()

    date = today.strftime("%Y-%m-%d")
    date_lt = today.strftime("%Y.%m.%d")


    # SAULĖ
    try:
        sun_url = (
            "https://api.sunrise-sunset.org/json"
            "?lat=54.6872"
            "&lng=25.2797"
            "&formatted=0"
        )

        sun_data = requests.get(sun_url).json()

        sunrise = sun_data["results"]["sunrise"][11:16]
        sunset = sun_data["results"]["sunset"][11:16]

        sun_text = (
            f"🌅 Tekėjimas: {sunrise}\n"
            f"🌇 Leidimasis: {sunset}"
        )

    except Exception as e:
        print("SUN ERROR:", e)
        sun_text = "Informacija nerasta"



    # ŠVENTĖS
    try:

        holidays_url = (
            f"https://date.nager.at/api/v3/PublicHolidays/"
            f"{today.year}/LT"
        )

        holidays = requests.get(holidays_url).json()

        today_holidays = [
            h["localName"]
            for h in holidays
            if h["date"] == date
        ]

        holiday_text = (
            "\n".join(today_holidays)
            if today_holidays
            else "Nėra"
        )

    except Exception as e:

        print("HOLIDAY ERROR:", e)
        holiday_text = "Informacija nerasta"



    # VARDADIENIAI
    try:

        name_url = (
            f"https://api.abalys.lt/vardadieniai/{date}"
        )

        names_data = requests.get(name_url).json()

        names = names_data.get("names", [])

        names_text = (
            ", ".join(names)
            if names
            else "Nėra"
        )

    except Exception as e:

        print("NAME ERROR:", e)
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

    message = get_day_data()

    send_message(message)
