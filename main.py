import os
import telebot

bot = telebot.TeleBot(os.environ["BOT_TOKEN"])

@bot.message_handler(commands=["start"])
def start(message):
    keyboard = telebot.types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )
    keyboard.row("📸 Косплей", "👤 Профиль")
    keyboard.row("💬 Помощь")

    bot.send_message(
        message.chat.id,
        "🖤 Добро пожаловать!\n"
        "Выбери раздел меню.",
        reply_markup=keyboard
    )

@bot.message_handler(func=lambda m: True)
def menu(message):
    answers = {
        "📸 Косплей": "Раздел косплей-фотографий.",
        "👤 Профиль": "Твой тестовый профиль.",
        "💬 Помощь": "Для начала введи /start."
    }
    bot.reply_to(
        message,
        answers.get(message.text, "Выбери кнопку меню.")
    )
