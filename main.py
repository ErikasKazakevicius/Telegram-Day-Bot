import requests
import json
import os
import random
from datetime import datetime
from zoneinfo import ZoneInfo


TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]


TIMEZONE = ZoneInfo("Europe/Vilnius")


def load_json(filename):

    try:

        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)

    except Exception as e:

        print(f"{filename} error:", e)

        return {}



def get_random_greeting():

    data = load_json("greetings.json")

    greetings = data.get(
        "greetings",
        []
    )

    if greetings:

        return random.choice(greetings)

    return "☀️ Nauja diena užkrauta. Sistema paleista."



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

        response.raise_for_status()

        data = response.json()

        sunrise = datetime.fromisoformat(
            data["results"]["sunrise"].replace("Z", "+00:00")
        ).astimezone(
            TIMEZONE
        ).strftime("%H:%M")

        sunset = datetime.fromisoformat(
            data["results"]["sunset"].replace("Z", "+00:00")
        ).astimezone(
            TIMEZONE
        ).strftime("%H:%M")

        return (
            f"🌅 Teka: {sunrise}\n"
            f"🌇 Leidžiasi: {sunset}"
        )

    except Exception as e:

        print("Sun error:", e)

        return "☀️ Saulės informacija nerasta"



def get_weather():

    try:

        latitude = 54.6872
        longitude = 25.2797

        url = (
            "https://api.open-meteo.com/v1/forecast"
            f"?latitude={latitude}"
            f"&longitude={longitude}"
            "&hourly=temperature_2m,precipitation_probability"
            "&timezone=Europe/Vilnius"
            "&forecast_days=1"
        )

        response = requests.get(
            url,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        times = data["hourly"]["time"]
        temperatures = data["hourly"]["temperature_2m"]
        rain_probabilities = data["hourly"]["precipitation_probability"]

        result = []

        for i, time_string in enumerate(times):

            hour = int(time_string[11:13])

            if 6 <= hour <= 22:

                temperature = temperatures[i]
                rain_probability = rain_probabilities[i]

                sign = "+" if temperature >= 0 else ""

                result.append(
                    f"{hour:02d}:00 - "
                    f"{sign}{temperature:.0f}°C ir "
                    f"{rain_probability}% 🌧️"
                )

        if not result:

            return "🌤️ Orų informacija nerasta"

        return (
            "🌧️ Lietaus ir temperatūros prognozė:\n"
            + "\n".join(result)
        )

    except Exception as e:

        print("Weather error:", e)

        return "🌤️ Orų informacija nerasta"



def get_holidays():

    data = load_json("holidays.json")

    today = datetime.now(
        TIMEZONE
    ).strftime("%m-%d")

    holidays = data.get(
        today,
        []
    )

    if not holidays:

        return "❌ Šiandien oficialių švenčių nėra"

    result = []

    for holiday in holidays:

        result.append(
            f"🧷 {holiday}"
        )

    return "\n".join(result)



def generate_message():

    today = datetime.now(
        TIMEZONE
    ).strftime("%Y.%m.%d")

    greeting = get_random_greeting()

    sun = get_sun()

    weather = get_weather()

    holidays = get_holidays()

    message = (
        f"{greeting}\n\n"
        f"📅 {today}\n\n"
        f"☀️ Saulė:\n"
        f"{sun}\n\n"
        f"{weather}\n\n"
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

    print("Telegram response:")
    print(response.text)



if __name__ == "__main__":

    print(
        "Bot started:",
        datetime.now(TIMEZONE)
    )

    message = generate_message()

    print(message)

    send_message(message)
