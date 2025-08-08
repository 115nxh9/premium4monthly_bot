import os
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters

# קריאת הטוקן מהמשתנה הסביבתי
TOKEN = os.getenv("BOT_TOKEN")

def start(update, context):
    update.message.reply_text("שלום! אני בוט הטלגרם שלך 🚀")

def echo(update, context):
    update.message.reply_text(update.message.text)

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, echo))

    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()
