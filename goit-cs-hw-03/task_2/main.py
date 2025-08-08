from pymongo import MongoClient
from pymongo.server_api import ServerApi
from pymongo.errors import ConnectionFailure, OperationFailure

# !!! ЗАМІНІТЬ ЦЕЙ РЯДОК НА ВАШ РЯДОК ПІДКЛЮЧЕННЯ ДО MONGODB ATLAS !!!
MONGO_URI = "mongodb+srv://<username>:<password>@cluster0.xxxxx.mongodb.net/?retryWrites=true&w=majority"

# Створення клієнта та підключення до сервера
client = MongoClient(MONGO_URI, server_api=ServerApi('1'))

# Вибір бази даних та колекції
db = client.cats_db
collection = db.cats

def check_connection():
    """Перевірка з'єднання з базою даних."""
    try:
        # The ismaster command is cheap and does not require auth.
        client.admin.command('ping')
        print("Підключення до MongoDB успішне.")
    except ConnectionFailure:
        print("Не вдалося підключитися до MongoDB.")
        exit()

def create_dummy_data():
    """Створення кількох записів для демонстрації."""
    try:
        collection.insert_many([
            {"name": "barsik", "age": 3, "features": ["ходить в капці", "дає себе гладити", "рудий"]},
            {"name": "murzik", "age": 5, "features": ["любить спати", "ловить мишей"]},
            {"name": "sonya", "age": 2, "features": ["грайлива", "пухнаста", "любить рибу"]}
        ])
        print("Тестові дані створено.")
    except OperationFailure as e:
        print(f"Помилка при створенні даних: {e}")


# --- Функції CRUD ---

def read_all():
    """Виводить всі записи з колекції."""
    try:
        print("\n--- Всі коти в базі ---")
        for cat in collection.find():
            print(cat)
    except OperationFailure as e:
        print(f"Помилка читання: {e}")

def read_by_name(name):
    """Знаходить та виводить запис за ім'ям кота."""
    try:
        print(f"\n--- Інформація про кота {name} ---")
        cat = collection.find_one({"name": name})
        if cat:
            print(cat)
        else:
            print(f"Кіт з ім'ям {name} не знайдений.")
    except OperationFailure as e:
        print(f"Помилка пошуку: {e}")

def update_age(name, new_age):
    """Оновлює вік кота за ім'ям."""
    try:
        result = collection.update_one({"name": name}, {"$set": {"age": new_age}})
        if result.modified_count > 0:
            print(f"Вік кота {name} оновлено на {new_age}.")
        else:
            print(f"Кіт з ім'ям {name} не знайдений або вік вже є {new_age}.")
    except OperationFailure as e:
        print(f"Помилка оновлення: {e}")

def add_feature(name, new_feature):
    """Додає нову характеристику коту за ім'ям."""
    try:
        result = collection.update_one({"name": name}, {"$addToSet": {"features": new_feature}})
        if result.modified_count > 0:
            print(f"Коту {name} додано нову характеристику: '{new_feature}'.")
        else:
            print(f"Кіт з ім'ям {name} не знайдений або така характеристика вже існує.")
    except OperationFailure as e:
        print(f"Помилка додавання характеристики: {e}")

def delete_by_name(name):
    """Видаляє запис за ім'ям кота."""
    try:
        result = collection.delete_one({"name": name})
        if result.deleted_count > 0:
            print(f"Запис про кота {name} видалено.")
        else:
            print(f"Кіт з ім'ям {name} не знайдений.")
    except OperationFailure as e:
        print(f"Помилка видалення: {e}")

def delete_all():
    """Видаляє всі записи з колекції."""
    try:
        result = collection.delete_many({})
        print(f"Видалено {result.deleted_count} записів.")
    except OperationFailure as e:
        print(f"Помилка видалення всіх записів: {e}")

if __name__ == '__main__':
    check_connection()
    
    # Для демонстрації можна розкоментувати наступні рядки
    # delete_all() # Очистити колекцію перед запуском
    # create_dummy_data() # Створити тестові дані

    # Приклад використання функцій
    read_all()
    read_by_name("barsik")
    update_age("barsik", 4)
    add_feature("barsik", "любить сметану")
    read_by_name("barsik")
    delete_by_name("murzik")
    read_all()
    # delete_all()
