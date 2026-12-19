import os
import requests
 from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

BOT_TOKEN = os.getenv("BOT_TOKEN")
TARGET_CHAT_ID = os.getenv("TARGET_CHAT_ID")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/dc/", methods=["GET", "POST"])
def webhook():
    if not BOT_TOKEN or not TARGET_CHAT_ID:
        return jsonify({"error": "Missing configuration"}), 500

    data = request.form if request.method == "POST" else request.args

    message = "\n".join(f"{k}: {v}" for k, v in data.items())

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    response = requests.post(
        url,
        json={"chat_id": TARGET_CHAT_ID, "text": message or "New request"},
        timeout=15
    )

    return jsonify({"status": "success"}), 200 if response.ok else 502
