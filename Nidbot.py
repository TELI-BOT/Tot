import json
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# JSON ফাইল লোড
with open("2Xzzz.json", "r") as f:
    data = json.load(f)

def find_info(number):
    for item in data:
        if item["number"] == number:
            return item
    return None

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Send a number:")

async def reply_number(update: Update, context: ContextTypes.DEFAULT_TYPE):
    number = update.message.text.strip()
    info = find_info(number)

    if info:
        msg = f"NID: {info['nid']}\nDOB: {info['dob']}"
    else:
        msg = "No data found."

    await update.message.reply_text(msg)

app = ApplicationBuilder().token("8781226190:AAEJMWDJ_ei1DevHWV6N1iICnqDFK3xS_sc").build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT, reply_number))

app.run_polling()
