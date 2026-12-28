# робота з JSON файлами
import json
import os
#1 знайти шлях до файлу бази даних  

DB_PATH = os.path.join("data", "db.json")

# 2 створити метод для завантаження даних з JSON файлу

def load_data():
    if not os.path.exists(DB_PATH):
        return {}

    with open(DB_PATH, "r", encoding="utf-8") as file:
        return json.load(file)
    # якщо файлу немає то повертає пустий словник {}
    #інакше  робить json.load() і повертає словник з даними

def save_db(db):
    if not os.path.exists("data"):
        os.makedirs("data")

    with open(DB_PATH, "w", encoding="utf-8") as file:
        json.dump(db, file)
    
    # створити папку data якщо її немає
    # зберегти словник db у JSON файл під назвою db.json
    
   