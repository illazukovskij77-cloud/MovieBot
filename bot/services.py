# правила статусів фільмів, оцінка фільма
from storage import *


#
def set_status(user_id, imdb_id, title, status):
    db = load_data()
    user_movies = db.setdefault(str(user_id), {})
    #old_movie = user_movies.get(imdb_id, {})
    user_movies[imdb_id] = {
        "title" : title,
        "imdb_id":imdb_id,
        "status":status
    }
    save_db(db)