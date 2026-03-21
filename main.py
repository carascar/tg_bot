from telebot import TeleBot, types
import requests
import os
from dotenv import load_dotenv

TOKEN = os.getenv('TOKEN')
load_dotenv()
bot = TeleBot(token=TOKEN)
chat_id = 1054108168
URL = 'https://api.thecatapi.com/v1/images/search'




def get_new_image():
    response = requests.get(URL).json()
    random_cat = response[0]['url']
    return random_cat


@bot.message_handler(commands=['newcat'])
def new_cat(message):
    chat = message.chat
    bot.send_photo(chat.id, get_new_image())


@bot.message_handler(commands=['start'])
def wake_up(message):
    chat = message.chat
    chat_id = chat.id
    name = chat.first_name
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button_newcat = types.KeyboardButton('/newcat')
    keyboard.add(button_newcat)
    bot.send_message(
        chat_id=chat_id,
        text=f'Привет, {name}, смотри какого котика я нашел тебе: ',
        reply_markup=keyboard,
    )
    bot.send_photo(chat.id, get_new_image())



@bot.message_handler(content_types=['text'])
def say_hi(message):
    chat = message.chat
    chat_id = chat.id
    bot.send_message(chat_id=chat_id, text='Привет, я KittyBot!')

bot.polling()