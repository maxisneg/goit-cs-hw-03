import psycopg2
from faker import Faker
import random
from contextlib import closing

# Ініціалізація Faker
fake = Faker()

# Параметри підключення до бази даних
# !!! ЗАМІНІТЬ ЦІ ЗНАЧЕННЯ НА ВАШІ !!!
DB_NAME = "your_db_name"
DB_USER = "your_user"
DB_PASSWORD = "your_password"
DB_HOST = "localhost"
DB_PORT = "5432"

def seed_data(conn):
    with conn.cursor() as cur:
        # --- Наповнення таблиці користувачів ---
        users = []
        for _ in range(10):  # Створимо 10 користувачів
            users.append((fake.name(), fake.unique.email()))
        
        cur.executemany("INSERT INTO users (fullname, email) VALUES (%s, %s)", users)
        cur.execute("SELECT id FROM users")
        user_ids = [row[0] for row in cur.fetchall()]

        # --- Наповнення таблиці статусів ---
        statuses = [('new',), ('in progress',), ('completed',)]
        cur.executemany("INSERT INTO status (name) VALUES (%s)", statuses)
        cur.execute("SELECT id FROM status")
        status_ids = [row[0] for row in cur.fetchall()]

        # --- Наповнення таблиці завдань ---
        tasks = []
        for _ in range(30):  # Створимо 30 завдань
            tasks.append((
                fake.sentence(nb_words=4),
                fake.text(),
                random.choice(status_ids),
                random.choice(user_ids)
            ))
        
        cur.executemany("INSERT INTO tasks (title, description, status_id, user_id) VALUES (%s, %s, %s, %s)", tasks)
        
        conn.commit()
        print("Базу даних успішно заповнено випадковими даними.")

if __name__ == '__main__':
    try:
        # Встановлення з'єднання
        with closing(psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST,
            port=DB_PORT
        )) as conn:
            seed_data(conn)
    except psycopg2.OperationalError as e:
        print(f"Помилка підключення до бази даних: {e}")
    except Exception as e:
        print(f"Виникла помилка: {e}")

