from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes


TOKEN = '7625463573:AAGN4DB01C3g4GzWqYnoNsRsy-tb8XEWY_k'



async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Напиши /photo, /site, /help или /about я бот")


async def send_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    with open("image.png", "rb") as photo:
        await update.message.reply_photo(photo)


async def open_site(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("https://itproger.com")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = (
        " *Доступные команды:*\n\n"
        "/start  запусk бота\n"
        "/photo  получить фото\n"
        "/site ссылка на сайт\n"
        "/help  список команд\n"
        "/about  информация о боте"
    )
    await update.message.reply_text(help_text, parse_mode="Markdown")



async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Это бот учебный!")


app = ApplicationBuilder().token(TOKEN).build()


app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("photo", send_photo))
app.add_handler(CommandHandler("site", open_site))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("about", about))

app.run_polling() 


