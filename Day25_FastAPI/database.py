import sqlite3
# Main practical challenge – Employee Management REST API
# Task 1 – Database setup
def get_connection():
    connection = sqlite3.connect("company.db")
    connection.row_factory = sqlite3.Row
    return connection
class EmployeeDatabase:
    def __init__(self):
        connection = get_connection()
        connection.execute("PRAGMA foreign_keys=ON")
        try:
            cursor = connection.cursor()
            cursor.execute("""
                        CREATE TABLE IF NOT EXISTS employees (
                            employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
                            employee_name TEXT NOT NULL,
                            email TEXT UNIQUE,
                            department TEXT,
                            experience INTEGER,
                            monthly_salary REAL
                        )
                    """)
            connection.commit()
        finally:
            connection.close()
employee_database = EmployeeDatabase()

def get_student_connection():
    connection = sqlite3.connect("students.db")
    connection.row_factory = sqlite3.Row
    return connection
class StudentDatabase:
    def __init__(self):
        connection = get_student_connection()
        try:
            cursor = connection.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    student_id INTEGER PRIMARY KEY,
                    student_name TEXT NOT NULL,
                    email TEXT UNIQUE,
                    marks INTEGER
                )
            """)
            connection.commit()
        finally:
            connection.close()
student_databse = StudentDatabase()

def get_product_connection():
    connection = sqlite3.connect("products.db")
    connection.row_factory = sqlite3.Row
    return connection
class ProductDatabase:
     def __init__(self):
        connection = get_product_connection()
        try:
            cursor = connection.cursor()
            # create table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    product_id INTEGER PRIMARY KEY,product_name TEXT NOT NULL,category TEXT,price INTEGER,quantity INTEGER
                )
            """)
            connection.commit()
        finally:
            connection.close()
product_database = ProductDatabase()
