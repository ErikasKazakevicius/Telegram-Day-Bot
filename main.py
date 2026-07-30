import requests
import json
import random
import os
from datetime import datetime
from zoneinfo import ZoneInfo


TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]


TIMEZONE = ZoneInfo("Europe/Vilnius")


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

        return "☀️ Nauja diena užkrauta."

    except Exception as e:

        print("Greeting error:", e)

        return "☀️ Nauja diena užkrauta."



def get_holidays():

    today = datetime.now(TIMEZONE)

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
                f"🧷 {holiday}"
                for holiday in holidays
            )


        return "✅ Šiandien nėra oficialių švenčių"


    except Exception as e:

        print("Holiday error:", e)

        return "✅ Informacija nerasta"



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
            sunrise.replace(
                "Z",
                "+00:00"
            )
        ).astimezone(
            TIMEZONE
        ).strftime("%H:%M")


        sunset = datetime.fromisoformat(
            sunset.replace(
                "Z",
                "+00:00"
            )
        ).astimezone(
            TIMEZONE
        ).strftime("%H:%M")


        return (
            f"🌅 Tekėjimas: {sunrise}\n"
            f"🌇 Leidimasis: {sunset}"
        )


    except Exception as e:

        print("Sun error:", e)

        return "🌅 Saulės informacija nerasta"



def create_message():

    today = datetime.now(
        TIMEZONE
    ).strftime(
        "%Y.%m.%d"
    )


    greeting = get_greeting()

    sun = get_sun()

    holidays = get_holidays()


    message = (
        f"{greeting}\n\n"
        f"📅 {today}\n\n"
        f"☀️ Saulė:\n"
        f"{sun}\n\n"
        f"🎉 Šventės:\n"
        f"{holidays}\n\n"
        f"DEBILIUKAI MIELI, LEZZZ GOOO! 🔥"
    )


    return message



def send_message(text):

    url = (
        "https://api.telegram.org/"
        f"bot{TOKEN}/sendMessage"
    )


    payload = {
        "chat_id": CHAT_ID,
        "text": text
    }


    response = requests.post(
        url,
        data=payload,
        timeout=10
    )


    print(
        response.text
    )



if __name__ == "__main__":

    msg = create_message()

    print(msg)

    send_message(msg)
