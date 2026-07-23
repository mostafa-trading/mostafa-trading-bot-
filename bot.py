from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "ضع_التوكن_الجديد_هنا"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("أهلاً بك في بوت مصطفى للتداول!")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

app.run_polling()
