import telebot
API_TOKEN = "9020278658:AAExsJnzyMk7jSMoJJo1qEVkRd3TxyLwaSQ"
bot = telebot.TeleBot(API_TOKEN)


@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
  bot.reply_to(message, "Salom! Men ishlayapman.")


@bot.message_handler(func=lambda message: True)
def echo_all(message):
  bot.reply_to(message, message.text)


bot.infinity_polling()
