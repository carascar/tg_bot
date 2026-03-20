from telebot import TeleBot


bot = TeleBot(token='7989136715:AAGTPIv_e4AzIXH0zQx_2RaYHwSQuFQMuUQ')
chat_id = 1054108168


@bot.message_handler(commands=['start'])
def wake_up(message):
    # В ответ на команду /start
    # должно быть отправлено сообщение "Спасибо, что включили меня".
    chat = message.chat
    chat_id = chat.id
    bot.send_message(chat_id=chat_id, text='Спасибо, что включили меня')

@bot.message_handler(content_types=['text'])
def say_hi(message):
    chat = message.chat
    chat_id = chat.id
    bot.send_message(chat_id=chat_id, text='Привет, я KittyBot!')

bot.polling()