from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# Your Bot Credentials
BOT_TOKEN = "9172775814:AAE3spRLOfPw1hvvyLDPDjQxGJ003nOurNo"
TARGET_CHAT_ID = "7933558417"

@app.route('/dc/', methods=['POST', 'GET'])
def webhook():
    # Capture data from the form or request
    data = request.form if request.method == 'POST' else request.args
    message_content = "\n".join([f"{k}: {v}" for k, v in data.items()])
    
    if not message_content:
        message_content = "New request received with no data."

    # Send to your Telegram Bot
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TARGET_CHAT_ID,
        "text": f"📩 **New Lead Captured**:\n\n{message_content}"
    }
    
    try:
        requests.post(url, json=payload)
        return jsonify({"status": "sent_to_telegram"}), 200
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
