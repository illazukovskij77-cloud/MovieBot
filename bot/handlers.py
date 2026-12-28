#функції бота start() searching() 

import movie_list
from telebot import types
from config import bot
from omdb import get_movie, search_movies
from services import set_status

@bot.message_handler(commands=["start"])
def start(message):
    name = message.from_user.first_name
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_search = types.KeyboardButton("Пошук фільму")
    btn_help = types.KeyboardButton("Довідка")
    btn_my_movies = types.KeyboardButton("Мої фільми")
    markup.add(btn_search, btn_help, btn_my_movies)
    bot.send_message(message.chat.id, f"Привіт {name}! Напиши назву фільму англійською:", reply_markup=markup)


def on_callback_status(call):
    return call.data.startswith("watched_") or call.data.startswith("want_")





def on_callback_info(call):
    return call.data.startswith("info_")


@bot.callback_query_handler(func=on_callback_info)
def callback_info(call):
    bot.send_chat_action(call.message.chat.id, "typing")
    imdb_id = call.data.split("_")[1]
    data = get_movie(imdb_id)
    markup = types.InlineKeyboardMarkup(resize_keyboard=True)
    btn_viewed = types.InlineKeyboardButton("Дивився", callback_data="watched_" + imdb_id)
    btn_wanttoview = types.InlineKeyboardButton("Хочу подивитися", callback_data="want_" + imdb_id)
    markup.add(btn_viewed, btn_wanttoview)

    if data:
        if data["Poster"] != "N/A":
            bot.send_photo(call.message.chat.id, data["Poster"], caption = movie_list.card_text(data), reply_markup=markup)

        else:
            bot.send_message(call.message.chat.id, movie_list.card_text(data), reply_markup=markup)     


    
@bot.callback_query_handler(func=on_callback_status)
def callback_status(call):
    
    status, imdb_id = call.data.split("_")

    data = get_movie(imdb_id)

    if not data:
        bot.answer_callback_query(call.id, "Не вдалося знайти фільм!")
        return

    set_status(call.from_user.id, imdb_id, data["Title"], status)
    
    if status == "want":
        bot.answer_callback_query(call.id, "Додано до Хочу подивитися")
    else:
        bot.answer_callback_query(call.id, "Додано до Переглянутих")
    




@bot.message_handler(content_types=["text"])
def searching(message):
    bot.send_chat_action(message.chat.id, "typing")

    if message.text == "Пошук фільму":
        bot.send_message(message.chat.id, "Введи назву фільму англійською:")
    elif message.text == "Довідка":
        bot.send_message(message.chat.id, "Напиши назву фільму англійською, і я знайду його в базі OMDb")
    elif message.text == "Мої фільми":
        pass
    else:
        movies = search_movies(message.text)
        print("movies:", movies)
        if movies:
            markup = movie_list.results_keyboard(movies)

            bot.send_message(message.chat.id, "Ось знайдені фільми:", reply_markup=markup)
        else:
            bot.send_message(message.chat.id, "Фільм не знайдено")
    