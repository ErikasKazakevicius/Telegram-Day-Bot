import requests
from datetime import datetime
import os


TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]


def get_day_data():

    today = datetime.now()
    date = today.strftime("%Y.%m.%d")

    # Laikinas stabilus variantas
    url = "https://api.quotable.io/random"

    try:
        quote_response = requests.get(url, timeout=10)
        quote_data = quote_response.json()

        quote = quote_data.get(
            "content",
            "Geros dienos!"
        )

    except:
        quote = "Geros dienos!"


    message = f"""
🌞 Labas rytas!

📅 {date}

🌅 Saulė:
Informacija ruošiama

👤 Vardadieniai:
Informacija ruošiama

🎉 Šventės:
Informacija ruošiama

💬 Dienos sentencija:
"{quote}"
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
