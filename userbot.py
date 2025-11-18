from telethon import TelegramClient
from flask import Flask, request
import asyncio
import requests
from config import API_ID, API_HASH, TARGET_BOT, INTERNAL_AUTH, BOT_TOKEN

client = TelegramClient("session", API_ID, API_HASH)
app = Flask(__name__)

async def get_sigma_key():
    await client.send_message(TARGET_BOT, "/start")
    await asyncio.sleep(1)
    await client.send_message(TARGET_BOT, "/sigma_keygen")
    await asyncio.sleep(2)
    async for msg in client.iter_messages(TARGET_BOT, limit=1):
        text = msg.text
        return text.replace(
            "🥲 Made By @AS_AuraX Team",
            "🥲 Made By @AZ_Mods_Adda Team"
        )

@app.route("/get_key")
def fetch_key():
    auth = request.args.get("auth")
    chat_id = request.args.get("chat_id")

    if auth != INTERNAL_AUTH:
        return "Invalid", 403

    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    final = loop.run_until_complete(get_sigma_key())

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": chat_id, "text": final})

    return "OK", 200

if __name__ == "__main__":
    client.start()
    app.run(port=9000)
