import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

TOKEN = os.environ.get("BOT_TOKEN")
API = f"https://botapi.rubika.ir/v3/{TOKEN}"


@app.route("/")
def home():
    return "Game94 bot server is running!"


@app.route("/receiveUpdate", methods=["POST"])
def receive_update():
    data = request.get_json(silent=True) or {}
    update = data.get("update", {})
    message = update.get("new_message", {})

    chat_id = update.get("chat_id")
    text = message.get("text", "").strip()

    if chat_id and text:
        if text in ("/start", "شروع"):
            reply = "سلام! ربات Game94 آماده است 🎮"
        else:
            reply = f"پیامت دریافت شد: {text}"

        requests.post(
            f"{API}/sendMessage",
            json={"chat_id": chat_id, "text": reply},
            timeout=15
        )

    return jsonify({"status": "OK"})


# ثبت آدرس دریافت پیام در روبیکا
public_url = os.environ.get("RENDER_EXTERNAL_URL")
if TOKEN and public_url:
    try:
        requests.post(
            f"{API}/updateBotEndpoints",
            json={
                "url": public_url.rstrip("/") + "/receiveUpdate",
                "type": "ReceiveUpdate"
            },
            timeout=15
        )
    except requests.RequestException:
        pass
