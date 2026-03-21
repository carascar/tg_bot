import logging
import requests
import os

from telebot import TeleBot, types
from dotenv import load_dotenv


load_dotenv()
TOKEN = os.getenv('TOKEN')
bot = TeleBot(token=TOKEN)
URL = 'https://api.thecatapi.com/v1/images/search'

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO,
)


def get_new_image():
    try:
        response = requests.get(URL)
    except Exception as error:
        logging.error(f'Ошибка при запросе к основному API: {error}')
        new_url = 'https://api.thedogapi.com/v1/images/search'
        response = requests.get(new_url)

    response = response.json()
    random_cat = response[0]['url']
    return random_cat


@bot.message_handler(commands=['newcat'])
def new_cat(message):
    chat = message.chat
    bot.send_photo(chat.id, get_new_image())


@bot.message_handler(commands=['start'])
def start(message):
    chat = message.chat
    chat_id = chat.id
    name = chat.first_name
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button_newcat = types.KeyboardButton('/newcat')
    button_start = types.KeyboardButton('/start')
    keyboard.add(button_start, button_newcat)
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

def main():
    bot.polling()

if __name__ == '__main__':
    main()