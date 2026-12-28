# клієнт OMDB
# з'єднується з Базою фільмів, відправляє запити, приймає  параметри запитів
# повертає дані з Бази фільмів
import json
import requests
from config import OMDB_KEY

BaseUrl = "http://omdbapi.com"


def get_movie(id):
    params = {
        "apikey" : OMDB_KEY,
        "i" : id        

    }
    response = requests.get(BaseUrl, params)
    data = response.json()
    if data.get("Response") == "True":
        return data
    return None
def search_movies(title):
    params = {
        "apikey" : OMDB_KEY,
        "s" : title

    }
    response = requests.get(BaseUrl, params)
    data = response.json()
    if data.get("Response") == "True":
        return data["Search"]
    return None

if __name__ == "__main__":
    a = (search_movies("Iron man"))

    b = get_movie(a[0]["imdbID"])
    with open("data/movie.json","w", encoding="utf-8") as file:
        json.dump(b, file, indent=4)