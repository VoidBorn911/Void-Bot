import logging
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

TELEGRAM_TOKEN = "8288582154:AAFTGuWTow-1RE1mSzls3pNiBjPp6iMK4Zk"
OPENROUTER_API_TOKEN = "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"

def get_ai_response(message: str) -> str:
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_TOKEN}",
        "Content-Type": "application/json",
        "Referer": "https://t.me/MativatsionVoid_bot",  # <-- TO‘G‘RILANDI!
        "X-Title": "Void AI Bot"
    }
    payload = {
        "model": "openai/gpt-3.5-turbo",  # <-- Ishonchli model
        "messages": [
            {"role": "user", "content": message}
        ]
    }

    response = requests.post(url, headers=headers, json=payload)
    if response.status_code == 200:
        return response.json()["choices"][0]["message"]["content"]
    else:
        return f"❌ AI javob bera olmadi. Kod: {response.status_code}, xatolik: {response.text}"

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    ai_reply = get_ai_response(user_message)
    await update.message.reply_text(ai_reply)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("✅ Telegram AI bot ishga tushdi...")
    app.run_polling()