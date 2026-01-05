from flask import Flask, request
from telegram import Bot

TOKEN = "8533843459:AAFahxEIhkIbwTEvDCa1SZVpIaeKi6NS8Jo"
CHAT_ID = "7128570212"

bot = Bot(token=TOKEN)
app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    signal = data.get("signal")
    price = data.get("price")
    msg = f"📊 Forex Signal\n🔹 {signal}\n💰 Price: {price}"
    bot.send_message(chat_id=CHAT_ID, text=msg)
    return {"status":"ok"}

app.run(host='0.0.0.0', port=5000)