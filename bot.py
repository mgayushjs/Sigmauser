from flask import Flask, request
import requests
from config import BOT_TOKEN, INTERNAL_AUTH

app = Flask(__name__)

@app.route(f"/{BOT_TOKEN}", methods=["POST"])
def bot():
    data = request.get_json()
    chat_id = data["message"]["chat"]["id"]
    text = data["message"].get("text", "")

    if text == "/start":
        requests.get(
            f"http://127.0.0.1:9000/get_key?chat_id={chat_id}&auth={INTERNAL_AUTH}"
        )
        send_message(chat_id, "⏳ Generating your Sigma Key…")
    return "OK", 200

def send_message(chat_id, text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": chat_id, "text": text})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
