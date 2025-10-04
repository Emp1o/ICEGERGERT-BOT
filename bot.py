import asyncio
from telegram import Update
from telegram.ext import Updater, CommandHandler, CallbackContext, ApplicationBuilder
import random

TOKEN = '7740592687:AAFUkoOGSg6gtRqTiB4YIpMKyMfo_6cvbX4'
async def start(update: Update, context: CallbackContext) -> None:
    await update.message.reply_text('Привет! Если вы поклонник ICEGERGERT, то вы выбрали правильного бота')
async def main():
    application = ApplicationBuilder().token(TOKEN).build()

    application.add_handler(CommandHandler("start", start))

    await application.run_polling()
    updater.idle()
if __name__ == '__main__':
    asyncio.run(main())

with open('text.txt') as f:
    random_text=[i for i in f.read().splitlines()]
stroca=random.choice(random_text)
async def swaga_command(update: Update, context: CallbackContext) -> None:
    await update.message.reply_text(stroca)
application = ApplicationBuilder().token(TOKEN).build()
application.add_handler(CommandHandler("swaga", swaga_command))

