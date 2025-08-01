import telebot
from telebot import types

# 🔐 Вставь сюда свой токен
bot = telebot.TeleBot('8196753017:AAHos8JKSz7xy-HPbO9YSwI1zow6p4t-EJM')

# 👉 Команда /start
@bot.message_handler(commands=['start'])
def handle_start(message):
    bot.send_message(message.chat.id, 'Привет! Я бот.')

# 👉 Команда /help
@bot.message_handler(commands=['help'])
def handle_help(message):
    bot.send_message(message.chat.id, 'Вот список команд:\n/start — начать\n/help — помощь\n/site — ссылка на сайт')

# 👉 Команда /site или /website
@bot.message_handler(commands=['site', 'website'])
def handle_site(message):
    markup = types.InlineKeyboardMarkup()
    btn = types.InlineKeyboardButton(text="Перейти на Ozon", url="https://www.ozon.ru")
    markup.add(btn)
    bot.send_message(message.chat.id, "Нажми на кнопку ниже:", reply_markup=markup)

# 🔄 Запуск бота
bot.polling()
