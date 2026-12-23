import sqlite3

# Task 1 – Database setup
DATABASE_NAME = "expenses.db"
def get_db():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.execute("PRAGMA foreign_keys = ON")
    connection.row_factory = sqlite3.Row
    try:
        yield connection
    finally:
        connection.close()
def create_table():
    connection = sqlite3.connect(DATABASE_NAME)
    try:
        cursor = connection.cursor()
        # cursor.execute("""
        #     CREATE TABLE IF NOT EXISTS categories(
        #         category_id	INTEGER PRIMARY KEY,
        #         category_name TEXT UNIQUE NOT NULL
        #     )
        # """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users(
                user_id	INTEGER	PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL  
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS expenses(
                expense_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                amount REAL NOT NULL CHECK(amount > 0),
                category TEXT NOT NULL,
                description TEXT,
                expense_date TEXT NOT NULL
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        """)
        connection.commit()
    finally:
        connection.close()
create_table()
