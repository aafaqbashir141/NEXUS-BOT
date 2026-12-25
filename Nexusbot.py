import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ["BOT_TOKEN"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "WELCOME TO NEXUS EDUCATION!\n"
        "SELECT YOUR CATEGORY:\n"
        "/class9\n/class10\n/class11\n/class12\n"
        "/nda\n/neet\n/jee\n/upsc\n/ssc\n/other\n"
        "/materials\n/mocktests\n/currentaffairs\n/notifications"
    )

messages = {
    "class9": "CLASS 9TH NOTES COMING SOON",
    "class10": "CLASS 10TH NOTES COMING SOON",
    "class11": "CLASS 11TH NOTES COMING SOON",
    "class12": "CLASS 12TH NOTES COMING SOON",
    "nda": "NDA STUDY MATERIAL COMING SOON",
    "neet": "NEET STUDY MATERIAL COMING SOON",
    "jee": "JEE STUDY MATERIAL COMING SOON",
    "upsc": "UPSC STUDY MATERIAL COMING SOON",
    "ssc": "SSC STUDY MATERIAL COMING SOON",
    "other": "OTHER EXAMS MATERIAL COMING SOON",
    "materials": "PDF NOTES COMING SOON",
    "mocktests": "MOCK TESTS COMING SOON",
    "currentaffairs": "CURRENT AFFAIRS COMING SOON",
    "notifications": "LATEST NOTIFICATIONS COMING SOON",
}

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # handles /Class9 and /class9@YourBot too
    command = update.message.text[1:].split()[0].split("@")[0].lower()
    await update.message.reply_text(messages[command])

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
for command in messages:
    app.add_handler(CommandHandler(command, reply))

print("NEXUS EDUCATION BOT IS RUNNING!")
app.run_webhook(
    listen="0.0.0.0",
    port=int(os.environ.get("PORT", 10000)),
    url_path="telegram",
    webhook_url=f"{os.environ['RENDER_EXTERNAL_URL']}/telegram",
    secret_token=os.environ["WEBHOOK_SECRET"],
)