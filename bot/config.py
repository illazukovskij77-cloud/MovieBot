# читання .env
# читання .env
import os
import telebot
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
OMDB_KEY = os.getenv("OMDB_KEY")

bot = telebot.TeleBot(BOT_TOKEN)