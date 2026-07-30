import requests
from datetime import datetime
from zoneinfo import ZoneInfo
import os


TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]


def get_names():

    today = datetime.now(
        ZoneInfo("Europe/Vilnius")
    )

    day = today.strftime("%d")
    month = today.strftime("%m")

    try:
        url = f"https://api.abalys.lt/vardadieniai/{month}/{day}"

        response = requests.get(url, timeout=10)

        data = response.json()

        if "names" in data:
            return ", ".join(data["names"])

        return "Informacija nerasta"

    except Exception as e:
        print("Names error:", e)
        return "Informacija nerasta"



def get_sun():

    try:

        # Lietuvos koordinatės
        lat = 54.6872
        lon = 25.2797

        url = (
            "https://api.sunrise-sunset.org/json"
            f"?lat={lat}&lng={lon}&formatted=0"
        )

        response = requests.get(url, timeout=10)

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


    message = f"""
🌞 Labas rytas!

📅 {date}

🌅 Saulė:
{sun_text}

👤 Vardadieniai:
{names_text}

🎉 Šventės:
Nėra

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


    response = requests.post(
        url,
        data=data,
        timeout=10
    )


    print(response.text)



if __name__ == "__main__":

    message = get_day_data()

    send_message(message)
