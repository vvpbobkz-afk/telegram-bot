import telebot

TOKEN = "8230651900:AAHI_ING0w4qS1s32PWQ4VCNil4_yo2DD-c"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Бот запущен.")

bot.infinity_polling()
