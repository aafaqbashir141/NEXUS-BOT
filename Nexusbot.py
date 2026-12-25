import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ["BOT_TOKEN"]
WEBHOOK_URL = os.environ["WEBHOOK_URL"]
PORT = int(os.environ.get("PORT", 10000))

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "WELCOME TO NEXUS EDUCATION!\n\n"
        "SELECT YOUR CATEGORY:\n"
        "/class9\n/class10\n/class11\n/class12\n"
        "/nda\n/neet\n/jee\n/upsc\n/ssc\n"
        "/materials\n/mocktests\n/notifications"
    )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

print("NEXUS BOT IS RUNNING!")

app.run_webhook(
    listen="0.0.0.0",
    port=PORT,
    url_path="telegram",
    webhook_url=WEBHOOK_URL
)
