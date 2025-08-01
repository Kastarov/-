import telebot

TOKEN = '8384591961:AAEJGUlDVJkviHMfBOjPJwr4eLqpwpt6yiA'
bot = telebot.TeleBot(TOKEN)

# Команда /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    keyboard = telebot.types.ReplyKeyboardMarkup(row_width=1, resize_keyboard=True)
    button1 = telebot.types.KeyboardButton('gucci')
    button2 = telebot.types.KeyboardButton('perfume')
    button3 = telebot.types.KeyboardButton('Video-Nike')
    button4 = telebot.types.KeyboardButton('Help')
    button5 = telebot.types.KeyboardButton('Audio')
    keyboard.add(button1, button2, button3, button4, button5)

    bot.send_message(message.chat.id, "Welcome to my shopping bot!", reply_markup=keyboard)

# Обработчик "gucci"
@bot.message_handler(func=lambda message: message.text == 'gucci')
def send_gucci(message):
    with open('kak-pravilno-vybrat-butsy_1616413946522842560.jpg', 'rb') as img:
        bot.send_photo(message.chat.id, img, caption="This is the first shirt. Nice!")

# Обработчик "perfume"
@bot.message_handler(func=lambda message: message.text == 'perfume')
def send_perfume(message):
    with open('441247_nike_sun_wood_man_edt_100_0_.jpg', 'rb') as img:
        bot.send_photo(message.chat.id, img, caption="Бул жакшы духт окшойт!")

# Обработчик "Video-Nike"
@bot.message_handler(func=lambda message: message.text == 'Video-Nike')
def send_video_nike(message):
    with open('video_2025-07-31_05-22-46.mp4', 'rb') as vid:
        bot.send_video(message.chat.id, vid, caption="Это видео.")

# Обработчик "Help"
@bot.message_handler(func=lambda message: message.text == 'Help')
def send_help(message):
    bot.send_message(message.chat.id, "Это справочное сообщение. Введите /start для начала работы с ботом.")

# Обработчик "Audio"
@bot.message_handler(func=lambda message: message.text == 'Audio')
def send_audio(message):
    with open('АДЛИН - No Love.mp3', 'rb') as audio:
        bot.send_audio(message.chat.id, audio, caption="Это аудиосообщение")

# Запуск бота
bot.polling()
