import requests
import json
from datetime import datetime
from zoneinfo import ZoneInfo
import os
import random


TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]


# -------------------------
# RANDOM GREETING
# -------------------------

def get_greeting():

    try:

        with open(
            "greetings.json",
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)


        greetings = data.get(
            "greetings",
            []
        )


        if greetings:
            return random.choice(greetings)


        return "☀️ Labas rytas!"


    except Exception as e:

        print("Greeting error:", e)

        return "☀️ Labas rytas!"



# -------------------------
# HOLIDAYS
# -------------------------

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


        return "• Šiandien oficialių švenčių nėra"


    except Exception as e:

        print("Holiday error:", e)

        return "• Informacija nerasta"



# -------------------------
# SUNRISE / SUNSET
# -------------------------

def get_sun():

    try:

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

        return "Informacija apie saulę nerasta"



# -------------------------
# MESSAGE BUILDER
# -------------------------

def get_day_data():

    today = datetime.now(
        ZoneInfo("Europe/Vilnius")
    )


    date = today.strftime(
        "%Y.%m.%d"
    )


    greeting = get_greeting()

    sun = get_sun()

    holidays = get_holidays()


    message = f"""
{greeting}

📅 {date}

🌅 Saulė:
{sun}

🎉 Šventės:
{holidays}

💪 Dienos tikslas:
Padaryk bent vieną dalyką, kuris pagerins tavo ateities versiją.
"""


    return message



# -------------------------
# TELEGRAM SEND
# -------------------------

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


    print(
        "Telegram:",
        response.text
    )



# -------------------------
# RUN
# -------------------------

if __name__ == "__main__":

    msg = get_day_data()

    print(msg)

    send_message(msg)
