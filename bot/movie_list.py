# кнопки з фільмами
#
from telebot import types

def button(text, data):
    return types.InlineKeyboardButton(text=text, callback_data=data)


def results_keyboard(movies):
    markup = types.InlineKeyboardMarkup()
    for movie in movies:
        btn = button(movie["Title"] +" " + movie["Year"], "info_" + movie["imdbID"])
        markup.add(btn)
    return markup


def card_text(movie):
    return f"Назва: {movie['Title']}\n" \
           f"Рік: {movie['Year']}\n" \
           f"Жанр: {movie['Genre']}\n" \
           f"Режисер: {movie['Director']}\n" \
           f"Актори: {movie['Actors']}\n" \
           f"Оцінка IMDb: {movie['imdbRating']}\n\n" \
           f"Опис: {movie['Plot']}"