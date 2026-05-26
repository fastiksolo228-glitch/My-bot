from telegram import Update, BotCommand, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "8985463572:AAFBnTJ86XkYdI_KPk9jIW00L0OXB7qPpOg"

# Клавиатура главного меню
MENU = ReplyKeyboardMarkup(
    [
        ["📋 Помощь", "ℹ️ О боте"],
        ["📞 Контакты", "⚙️ Настройки"],
    ],
    resize_keyboard=True
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Привет! Я твой бот.\nВыбери пункт меню ниже:",
        reply_markup=MENU
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("❓ Здесь будет справка.")

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("ℹ️ Это мой Telegram-бот.")

async def contacts(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📞 Контакты: @Fastik_biznes")

async def settings(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("⚙️ Настройки пока недоступны.")

async def handle_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text == "📋 Помощь":
        await help_command(update, context)
    elif text == "ℹ️ О боте":
        await about(update, context)
    elif text == "📞 Контакты":
        await contacts(update, context)
    elif text == "⚙️ Настройки":
        await settings(update, context)

async def post_init(app):
    await app.bot.set_my_commands([
        BotCommand("start", "Запустить бота"),
        BotCommand("help", "Помощь"),
    ])

def main():
    app = Application.builder().token(TOKEN).post_init(post_init).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_menu))

    print("Бот запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()