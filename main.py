import requests
import json
import os
import random
import math

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from bs4 import BeautifulSoup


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

        today = datetime.now(
            TIMEZONE
        ).date()

        yesterday = today - timedelta(days=1)

        url = (
            "https://api.sunrise-sunset.org/json"
            f"?lat={latitude}"
            f"&lng={longitude}"
            f"&date={today}"
            "&formatted=0"
        )

        yesterday_url = (
            "https://api.sunrise-sunset.org/json"
            f"?lat={latitude}"
            f"&lng={longitude}"
            f"&date={yesterday}"
            "&formatted=0"
        )

        response = requests.get(
            url,
            timeout=10
        )

        response.raise_for_status()

        yesterday_response = requests.get(
            yesterday_url,
            timeout=10
        )

        yesterday_response.raise_for_status()

        data = response.json()
        yesterday_data = yesterday_response.json()

        sunrise = datetime.fromisoformat(
            data["results"]["sunrise"].replace(
                "Z",
                "+00:00"
            )
        ).astimezone(
            TIMEZONE
        )

        sunset = datetime.fromisoformat(
            data["results"]["sunset"].replace(
                "Z",
                "+00:00"
            )
        ).astimezone(
            TIMEZONE
        )

        yesterday_sunrise = datetime.fromisoformat(
            yesterday_data["results"]["sunrise"].replace(
                "Z",
                "+00:00"
            )
        ).astimezone(
            TIMEZONE
        )

        yesterday_sunset = datetime.fromisoformat(
            yesterday_data["results"]["sunset"].replace(
                "Z",
                "+00:00"
            )
        ).astimezone(
            TIMEZONE
        )

        today_day_length = (
            sunset - sunrise
        )

        yesterday_day_length = (
            yesterday_sunset - yesterday_sunrise
        )

        difference = (
            today_day_length
            - yesterday_day_length
        )

        difference_seconds = int(
            difference.total_seconds()
        )

        absolute_seconds = abs(
            difference_seconds
        )

        minutes = absolute_seconds // 60
        seconds = absolute_seconds % 60

        sunrise_text = sunrise.strftime(
            "%H:%M"
        )

        sunset_text = sunset.strftime(
            "%H:%M"
        )

        if difference_seconds > 0:

            comparison = (
                f"📈 Diena {minutes} min. "
                f"{seconds:02d} sek. ilgesnė nei vakar"
            )

        elif difference_seconds < 0:

            comparison = (
                f"📉 Diena {minutes} min. "
                f"{seconds:02d} sek. trumpesnė nei vakar"
            )

        else:

            comparison = (
                "🟰 Dienos ilgis toks pats kaip vakar"
            )

        return (
            f"🌅 Teka: {sunrise_text}\n"
            f"🌇 Leidžiasi: {sunset_text}\n"
            f"{comparison}"
        )

    except Exception as e:

        print(
            "Sun error:",
            e
        )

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

        temperatures = (
            data["hourly"]["temperature_2m"]
        )

        rain_probabilities = (
            data["hourly"]["precipitation_probability"]
        )

        result = []

        for i, time_string in enumerate(times):

            hour = int(
                time_string[11:13]
            )

            if 6 <= hour <= 22:

                temperature = temperatures[i]

                rain_probability = (
                    rain_probabilities[i]
                )

                sign = (
                    "+"
                    if temperature >= 0
                    else ""
                )

                result.append(
                    f"{hour:02d}:00 - "
                    f"{sign}{temperature:.0f}°C ir "
                    f"{rain_probability}% 🌧️"
                )

        if not result:

            return (
                "🌤️ Orų informacija nerasta"
            )

        return (
            "🌧️ Lietaus ir temperatūros prognozė:\n"
            + "\n".join(result)
        )

    except Exception as e:

        print(
            "Weather error:",
            e
        )

        return (
            "🌤️ Orų informacija nerasta"
        )



def get_year_progress():

    try:

        now = datetime.now(
            TIMEZONE
        )

        year = now.year

        start_of_year = datetime(
            year,
            1,
            1,
            tzinfo=TIMEZONE
        )

        start_of_next_year = datetime(
            year + 1,
            1,
            1,
            tzinfo=TIMEZONE
        )

        total_days = (
            start_of_next_year.date()
            - start_of_year.date()
        ).days

        day_of_year = (
            now.date()
            - start_of_year.date()
        ).days + 1

        percentage = (
            day_of_year
            / total_days
        ) * 100

        days_until_next_year = (
            start_of_next_year.date()
            - now.date()
        ).days

        christmas = datetime(
            year,
            12,
            25,
            tzinfo=TIMEZONE
        ).date()

        days_until_christmas = (
            christmas
            - now.date()
        ).days

        return (
            f"📊 Metų progresas\n\n"
            f"💀 Jau prapisom "
            f"{percentage:.1f}% metų 😎\n"
            f"⏳ Iki {year + 1} metų liko "
            f"{days_until_next_year} d. 🎆🍾\n"
            f"🎄 Iki Kalėdų liko tik "
            f"{days_until_christmas} d. "
            f"🎅🎁🎄😎"
        )

    except Exception as e:

        print(
            "Year progress error:",
            e
        )

        return (
            "📊 Metų progresas nerastas"
        )



def get_moon():

    try:

        today = datetime.now(
            TIMEZONE
        ).date()

        known_new_moon = datetime(
            2000,
            1,
            6,
            18,
            14,
            tzinfo=ZoneInfo("UTC")
        )

        current_datetime = datetime(
            today.year,
            today.month,
            today.day,
            tzinfo=TIMEZONE
        ).astimezone(
            ZoneInfo("UTC")
        )

        days_since_new_moon = (
            current_datetime
            - known_new_moon
        ).total_seconds() / 86400

        synodic_month = 29.53058867

        moon_age = (
            days_since_new_moon
            % synodic_month
        )

        illumination = (
            (
                1
                - math.cos(
                    2
                    * math.pi
                    * moon_age
                    / synodic_month
                )
            )
            / 2
        ) * 100

        illumination = round(
            illumination
        )

        if moon_age < 1.84566:

            phase = "Jaunatis"
            emoji = "🌑"

        elif moon_age < 7.38264:

            phase = "Augantis Mėnulis"
            emoji = "🌒"

        elif moon_age < 9.22830:

            phase = "Pirmasis ketvirtis"
            emoji = "🌓"

        elif moon_age < 14.76529:

            phase = "Augantis Mėnulis"
            emoji = "🌔"

        elif moon_age < 16.61095:

            phase = "Pilnatis"
            emoji = "🌕"

        elif moon_age < 22.14793:

            phase = "Dilstantis Mėnulis"
            emoji = "🌖"

        elif moon_age < 23.99359:

            phase = "Paskutinis ketvirtis"
            emoji = "🌗"

        else:

            phase = "Dilstantis Mėnulis"
            emoji = "🌘"

        days_to_full_moon = (
            14.76529
            - moon_age
        )

        if days_to_full_moon <= 0:

            days_to_full_moon += (
                synodic_month
            )

        days_to_full_moon = round(
            days_to_full_moon
        )

        return (
            f"🌙 Mėnulis\n\n"
            f"{emoji} Fazė "
            f"{illumination}%\n"
            f"✨ {phase}\n"
            f"📅 Iki pilnaties ~"
            f"{days_to_full_moon} dienų"
        )

    except Exception as e:

        print(
            "Moon error:",
            e
        )

        return (
            "🌙 Mėnulio informacija nerasta"
        )



def get_name_days():

    try:

        today = datetime.now(
            TIMEZONE
        ).strftime(
            "%Y.%m.%d"
        )

        url = (
            f"https://day.lt/diena/{today}"
        )

        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-Agent": (
                    "Mozilla/5.0 "
                    "(Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 "
                    "(KHTML, like Gecko) "
                    "Chrome/150.0 "
                    "Safari/537.36"
                )
            }
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # Visas puslapio tekstas
        # naudojamas tik diagnostikai

        page_text = soup.get_text(
            " ",
            strip=True
        )

        print(
            "day.lt page loaded:",
            len(page_text),
            "characters"
        )

        # Ieškome elemento, kuriame yra
        # vardadienių informacija.

        candidates = []

        for element in soup.find_all(
            ["div", "p", "span", "section", "li"]
        ):

            text = element.get_text(
                " ",
                strip=True
            )

            if not text:
                continue

            lower_text = text.lower()

            if (
                "vardadien" in lower_text
                or "vardai" in lower_text
            ):

                candidates.append(
                    element
                )

        # Pirmiausia bandome rasti trumpą
        # vardadienių bloką.

        for element in candidates:

            text = element.get_text(
                " ",
                strip=True
            )

            if len(text) > 500:
                continue

            links = element.find_all(
                "a"
            )

            names = []

            for link in links:

                name = link.get_text(
                    " ",
                    strip=True
                )

                if (
                    name
                    and 2 <= len(name) <= 30
                    and name[0].isupper()
                ):

                    names.append(
                        name
                    )

            # Pašaliname dublikatus

            unique_names = []

            for name in names:

                if name not in unique_names:

                    unique_names.append(
                        name
                    )

            if unique_names:

                return (
                    "🎂 Vardadieniai:\n"
                    + ", ".join(
                        unique_names
                    )
                )

        # Atsarginis variantas:
        # ieškome nuorodų visame puslapyje.

        all_links = soup.find_all(
            "a"
        )

        possible_names = []

        for link in all_links:

            name = link.get_text(
                " ",
                strip=True
            )

            if not name:
                continue

            if (
                2 <= len(name) <= 30
                and name[0].isupper()
                and not any(
                    char.isdigit()
                    for char in name
                )
            ):

                possible_names.append(
                    name
                )

        unique_names = []

        for name in possible_names:

            if name not in unique_names:

                unique_names.append(
                    name
                )

        # Jei randame bent kelis potencialius vardus,
        # paimame pirmuosius.

        if len(unique_names) >= 2:

            return (
                "🎂 Vardadieniai:\n"
                + ", ".join(
                    unique_names[:10]
                )
            )

        return (
            "🎂 Vardadienių informacija nerasta"
        )

    except Exception as e:

        print(
            "Name days error:",
            e
        )

        return (
            "🎂 Vardadienių informacija nerasta"
        )



def get_holidays():

    data = load_json(
        "holidays.json"
    )

    today = datetime.now(
        TIMEZONE
    ).strftime(
        "%m-%d"
    )

    holidays = data.get(
        today,
        []
    )

    if not holidays:

        return (
            "❌ Šiandien oficialių "
            "švenčių nėra"
        )

    result = []

    for holiday in holidays:

        result.append(
            f"🧷 {holiday}"
        )

    return "\n".join(
        result
    )



def generate_message():

    today = datetime.now(
        TIMEZONE
    ).strftime(
        "%Y.%m.%d"
    )

    greeting = get_random_greeting()

    sun = get_sun()

    weather = get_weather()

    year_progress = get_year_progress()

    moon = get_moon()

    name_days = get_name_days()

    holidays = get_holidays()

    message = (
        f"{greeting}\n\n"
        f"📅 {today}\n\n"
        f"☀️ Saulė:\n"
        f"{sun}\n\n"
        f"{weather}\n\n"
        f"{year_progress}\n\n"
        f"{moon}\n\n"
        f"{name_days}\n\n"
        f"🎉 Šventės:\n"
        f"{holidays}\n\n"
        f"Neskausmingos, o vėliau - "
        f"ir sportiškos dienos!😜🔥"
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
        "Telegram response:"
    )

    print(
        response.text
    )



if __name__ == "__main__":

    print(
        "Bot started:",
        datetime.now(
            TIMEZONE
        )
    )

    message = generate_message()

    print(
        message
    )

    send_message(
        message
    )
