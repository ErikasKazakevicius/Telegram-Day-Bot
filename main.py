import requests
import json
from datetime import datetime
from zoneinfo import ZoneInfo
import os


TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]


def get_names():

    today = datetime.now(
        ZoneInfo("Europe/Vilnius")
    )

    key = today.strftime("%m-%d")


    try:

        with open(
            "names.json",
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)


        names = data.get(
            key,
            []
        )


        if names:
            return ", ".join(names)


        return "Vardadienių nėra"


    except Exception as e:

        print("Names error:", e)

        return "Informacija nerasta"



def get_holidays():

    today = datetime.now(
        ZoneInfo("Europe/Vilnius")
    )

    key = today.strftime("%m-%d")


    try:

        with open(
            "holidays.json",
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)


        holidays = data.get(
            key,
            []
        )


        if holidays:
            return "\n".join(
                [
                    f"• {holiday}"
                    for holiday in holidays
                ]
            )


        return "Švenčių nėra"


    except Exception as e:

        print("Holiday error:", e)

        return "Informacija nerasta"



def get_sun():

    try:

        # Vilnius
        latitude = 54.6872
        longitude = 25.2797


        url = (
            "https://api.sunrise-sunset.org/json"
            f"?lat={latitude}&lng={longitude}&formatted=0"
        )


        response = requests.get(
            url,
            timeout=10
        )


        data = response.json()


        sunrise = data["results"]["sunrise"]
        sunset = data["results"]["sunset"]


        sunrise = datetime.fromisoformat(
            sunrise.replace("Z", "+00:00")
        ).astimezone(
            ZoneInfo("Europe/Vilnius")
        ).strftime("%H:%M")


        sunset = datetime.fromisoformat(
            sunset.replace("Z", "+00:00")
        ).astimezone(
            ZoneInfo("Europe/Vilnius")
        ).strftime("%H:%M")


        return (
            f"🌅 Tekėjimas: {sunrise}\n"
            f"🌇 Leidimasis: {sunset}"
        )


    except Exception as e:

        print("Sun error:", e)

        return "Informacija nerasta"



def get_day_data():

    today = datetime.now(
        ZoneInfo("Europe/Vilnius")
    )


    date = today.strftime("%Y.%m.%d")


    sun_text = get_sun()

    names_text = get_names()

    holidays_text = get_holidays()


    message = f"""
🌞 Labas rytas!

📅 {date}

🌅 Saulė:
{sun_text}

👤 Vardadieniai:
{names_text}

🎉 Šventės:
{holidays_text}

💬 Dienos sentencija:
"Geros dienos!"
"""


    return message



def send_message(text):

    url = (
        "https://api.telegram.org/"
        f"bot{TOKEN}/sendMessage"
    )


    data = {
        "chat_id": CHAT_ID,
        "text": text
    }


    response = requests.post(
        url,
        data=data,
        timeout=10
    )


    print("Telegram:", response.text)



if __name__ == "__main__":

    msg = get_day_data()

    print(msg)

    send_message(msg)
