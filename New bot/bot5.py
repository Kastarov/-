import telebot
import os

# 🔐 Вставь сюда свой токен от BotFather
TOKEN = '7625463573:AAGN4DB01C3g4GzWqYnoNsRsy-tb8XEWY_k'
bot = telebot.TeleBot(TOKEN)

# 📁 Создаем папку uploads, если ее нет
if not os.path.exists('uploads'):
    os.makedirs('uploads')

# 📷 Обработка фото
@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    # Получаем файл
    file_info = bot.get_file(message.photo[-1].file_id)
    downloaded_file = bot.download_file(file_info.file_path)

    # Сохраняем файл в папку uploads
    filename = f"uploads/photo_{message.message_id}.jpg"
    with open(filename, 'wb') as new_file:
        new_file.write(downloaded_file)

    # Ответ пользователю
    bot.send_message(message.chat.id, "Файл сохранен!")

# 📄 Обработка документов
@bot.message_handler(content_types=['document'])
def handle_document(message):
    # Получаем файл
    file_info = bot.get_file(message.document.file_id)
    downloaded_file = bot.download_file(file_info.file_path)

    # Сохраняем файл в папку uploads
    filename = f"uploads/{message.document.file_name}"
    with open(filename, 'wb') as new_file:
        new_file.write(downloaded_file)

    # Ответ пользователю
    bot.send_message(message.chat.id, "Файл сохранен!")

# ▶️ Запуск бота
bot.polling()
