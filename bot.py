from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

BOT_TOKEN = "8774501138:AAE3bt41L0d3I-1h5c-r1HnupeJb7969pLs"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("✅ البوت يعمل!\nأرسل /deploy")

async def deploy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🚀 تم استقبال طلبك (تطوير لاحق)")

app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("deploy", deploy))

app.run_polling()
