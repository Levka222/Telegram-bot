from telebot import TeleBot
from telebot import types
from os import getenv
from dotenv import load_dotenv


load_dotenv()
api_token = getenv("API_KEY")

bot = TeleBot(api_token)


@bot.message_handler(commands=['start'])
def send_welcome_message(message: types.Message):
    bot.reply_to(message, "hello")


@bot.message_handler(func=lambda message: True)
def echo_all(message):
    """Echo every message back to the user"""
    bot.reply_to(message, message.text)


if __name__ == '__main__':
    print("🤖 Echo bot is running...")
    bot.infinity_polling()
