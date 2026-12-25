import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "WELCOME TO NEXUS EDUCATION!\n"
        "Choose your category:\n"
        "/class9\n/class10\n/class11\n/class12\n"
        "/nda\n/neet\n/jee\n/upsc\n/ssc\n"
        "/materials\n/mocktests\n/notifications"
    )

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

print("NEXUS BOT RUNNING")
python-telegram-bot[webhooks]
python-telegram-bot

