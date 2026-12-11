import sqlite3
# Main practical challenge – Employee Database Management System
# Task 1 – Database connection and table creation (4 marks)
class EmployeeDatabase:
    def __init__(self):
        self.connection = sqlite3.connect("employee_management.db")
        self.cursor = self.connection.cursor()
        self.create_table()
    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                employee_id TEXT PRIMARY KEY,
                employee_name TEXT NOT NULL,
                department TEXT,
                experience INTEGER,
                monthly_salary REAL
            )
        """)
        self.connection.commit()
# Task 2 – Insert employee records (4 marks)
    def add_employee(self,employee_id,employee_name,department,experience,monthly_salary):
        try:
            self.cursor.execute(
                "INSERT INTO employees VALUES (?,?,?,?,?)",
                (employee_id,employee_name,department,experience,monthly_salary)
            )
            self.connection.commit()
        except sqlite3.IntegrityError as err:
            print("Error: ", err)
# Task 3 – Display and search employees (4 marks)
    def display_employees(self):
        self.cursor.execute("SELECT * FROM employees")
        result = self.cursor.fetchall()
        if result:
            for record in result:
                print(record)
        else:
            print("No employee exist.")
    def search_employee(self,employee_id):
        self.cursor.execute("SELECT * FROM employees WHERE employee_id = ?",
                       (employee_id,)
                       )
        result = self.cursor.fetchone()
        print(result if result else "No matching employee exists.")
    def is_employee_exists(self,employee_id):
        self.cursor.execute("SELECT * FROM employees WHERE employee_id = ?",
                               (employee_id,)
                               )
        result = self.cursor.fetchone()
        return True if result else False
# Task 4 – Update and delete employees (4 marks)
    def update_employee_salary(self,employee_id, new_salary):
        if self.is_employee_exists(employee_id):
            self.cursor.execute("UPDATE employees SET monthly_salary = ? WHERE employee_id = ?",
                        (new_salary,employee_id)
                        )
            self.connection.commit()
            print("Employee salary updated.")
        else:
            print("No matching employee found.")
    def delete_employee(self,employee_id):
        if self.is_employee_exists(employee_id):
            self.cursor.execute("DELETE FROM employees WHERE employee_id = ?",
                           (employee_id,)
                           )
            self.connection.commit()
            print("Employee deleted.")
        else:
            print("No matching employee found.")
    def close_database(self):
        self.connection.close()
employee_database = EmployeeDatabase()
employee_database.add_employee("EMP101","Alex","IT",6,80000)
employee_database.add_employee("EMP102","Priya","HR",3,60000)
employee_database.add_employee("EMP103","Rahul","Finance",8,90000)
employee_database.add_employee("EMP104","Neha","IT",4,75000)
employee_database.add_employee("EMP105","John","Admin",10,100000)
employee_database.display_employees()
employee_database.search_employee('EMP103')
employee_database.search_employee('EMP108')
employee_database.update_employee_salary('EMP102',70000)
employee_database.delete_employee('EMP105')
employee_database.display_employees()

# Exercise 1 – Student Database Management (5 marks)
class Student:
    global connection_student
    global cursor_student
    connection_student = sqlite3.connect("student_management.db")
    cursor_student = connection_student.cursor()
    # create table
    cursor_student.execute("CREATE TABLE IF NOT EXISTS students (student_id TEXT PRIMARY KEY,student_name TEXT NOT NULL,course TEXT,marks INTEGER)")
    connection_student.commit()
    def add_student(student_id,student_name,course,marks):
        try:
            cursor_student.execute(
                "INSERT INTO students VALUES (?,?,?,?)",
                (student_id,student_name,course,marks)
            )
            connection_student.commit()
        except sqlite3.IntegrityError as err:
            print("Error: ", err)
    def display_student():
        cursor_student.execute("SELECT * FROM students")
        result = cursor_student.fetchall()
        if result:
            for record in result:
                print(record)
        else:
            print("No student exist.")
    def search_student(student_id):
        cursor_student.execute("SELECT * FROM students WHERE student_id = ?",
                       (student_id,)
                       )
        result = cursor_student.fetchone()
        print(result if result else "No matching student exists.")
    def is_student_exists(student_id):
        cursor_student.execute("SELECT * FROM students WHERE student_id = ?",
                               (student_id,)
                               )
        result = cursor_student.fetchone()
        return True if result else False
    def update_student_marks(student_id, new_marks):
        if Student.is_student_exists(student_id):
            cursor_student.execute("UPDATE students SET marks = ? WHERE student_id = ?",
                        (new_marks,student_id)
                        )
            connection_student.commit()
            print("Student marks updated.")
        else:
            print("No matching student found.")
    def close_database():
        connection_student.close()
Student.add_student('S1','Alex','Python',85)
Student.add_student('S2','Priya','SQL',88)
Student.display_student()
Student.search_student('S2')
Student.search_student('S5')
Student.update_student_marks('S1',90)
Student.display_student()
Student.close_database()

# Exercise 2 – Product Inventory Database (5 marks)
class Product:
    global connection_product
    global cursor_product
    connection_product = sqlite3.connect("product_management.db")
    cursor_product = connection_product.cursor()
    cursor_product.execute("CREATE TABLE IF NOT EXISTS products (product_id TEXT PRIMARY KEY,product_name TEXT NOT NULL,category TEXT,price INTEGER,quantity INTEGER)")
    connection_product.commit()
    def add_product(product_id,product_name,category,price,quantity):
        try:
            cursor_product.execute(
                "INSERT INTO products VALUES (?,?,?,?,?)",
                (product_id,product_name,category,price,quantity)
            )
            connection_product.commit()
        except sqlite3.IntegrityError as err:
            print("Error: ", err)
    def display_products():
        cursor_product.execute("SELECT * FROM products")
        result = cursor_product.fetchall()
        if result:
            for record in result:
                print(record)
        else:
            print("No product found.")
    def calculate_total_inventry():
        cursor_product.execute("SELECT price,quantity FROM products")
        result = cursor_product.fetchall()
        if result:
            total = 0
            for record in result:
                total += (record[-2] * record[-1])
            print("Total inventory value: ", total)
        else:
            print("No product found.")
    def search_products_by_category(category):
        cursor_product.execute("SELECT * FROM products WHERE category = ?",
                               (category,)
                               )
        result = cursor_product.fetchall()
        if result:
            for record in result:
                print(record)
        else:
            print("No matching product found.")
    def is_product_exists(product_id):
        cursor_product.execute("SELECT * FROM products WHERE product_id = ?",
                               (product_id,)
                               )
        result = cursor_product.fetchone()
        return True if result else False
    def update_product_quantity(product_id, new_quantity):
        if Product.is_product_exists(product_id):
            cursor_product.execute("UPDATE products SET quantity = ? WHERE product_id = ?",
                        (new_quantity,product_id)
                        )
            connection_product.commit()
            print("Product quantity updated.")
        else:
            print("No matching product found.")
    def close_database():
        connection_product.close()
Product.add_product('P1','Pen','Stationery',5,50)
Product.add_product('P2','Shirt','Cloths',2,500)
Product.add_product('P3','Lipstick','Cosmetics',4,70)
Product.add_product('P4','Pants','Cloths',5,1000)
Product.add_product('P5','T-shirts','Cloths',10,500)
Product.display_products()
Product.calculate_total_inventry()
Product.search_products_by_category('Cloths')
Product.search_products_by_category('cloths')
Product.update_product_quantity('P1',100)
Product.display_products()
Product.calculate_total_inventry()
Product.close_database()

# Exercise 3 – Employee Salary Reports (5 marks)
employee_database.display_employees()
employee_database.cursor.execute("SELECT * FROM employees WHERE monthly_salary > ?",
               (70000,)
               )
records = employee_database.cursor.fetchall()
if records:
    print("Employees whose salary > 70000:")
    for record in records:
        print(record)
employee_database.cursor.execute("SELECT * FROM employees WHERE department = ?",
               ('IT',)
               )
records = employee_database.cursor.fetchall()
if records:
    print("Employees from IT department:")
    for record in records:
        print(record)
def calculate_average_salary():
    employee_database.cursor.execute("SELECT AVG(monthly_salary) FROM employees")
    result = employee_database.cursor.fetchone()
    print("Average salry: ", result[0])
def calculate_highest_salary():
    employee_database.cursor.execute("SELECT MAX(monthly_salary) FROM employees")
    result = employee_database.cursor.fetchone()
    print("Highest salry: ", result[0])
def calculate_total_count():
    employee_database.cursor.execute("SELECT COUNT(*) FROM employees")
    result = employee_database.cursor.fetchone()
    print("Total employees count: ", result[0])
calculate_average_salary()
calculate_highest_salary()
calculate_total_count()
employee_database.close_database()

# Day 22 assessment – 50 marks
# 1. What is SQLite? Explain two advantages of using SQLite over JSON or CSV files.
# Ans: SQLite is a lightweight relational database. It doesn't require a separate database server. It stores data in a single database file. It's useful for small applications,prototypes and local storage.

# 2. What is the difference between a database, table, row, and column?
# Ans: A database is an organized collection of information that can be stored, accessed, managed, and updated efficiently.
# Table is a structured format made from rows and columns.

# 3. Explain the purpose of connection, cursor, execute(), and commit() in Python SQLite.
# Ans: The purpose of connection is to connect with database and syntax is sqlite3.connect("company.db"). we can get cursor from a connection using syntax cursor = connection.cursor(). using cursor we can execute SQL queries with syntax cursor.execute().
# we can use connection.commit() to save changes.

# 4. Explain CRUD operations with suitable SQL examples.
# Ans: CRUD means Create, Read, Update, and Delete.
# Create: cursor.execute(
#     "INSERT INTO employees VALUES (?, ?, ?, ?, ?)",
#     ("EMP102", "Priya", "HR", 3, 60000)
# )
# connection.commit()
# Read: cursor.execute("SELECT * FROM employees")
# records = cursor.fetchall()
# for record in records:
#     print(record)
# Update: cursor.execute(
#     "UPDATE employees SET monthly_salary = ? WHERE employee_id = ?",
#     (75000, "EMP102")
# )
# connection.commit()
# Delete: cursor.execute(
#     "DELETE FROM employees WHERE employee_id = ?",
#     ("EMP102",)
# )
# connection.commit()

# 5. Why should we use parameterized queries instead of f-strings when executing SQL queries? Explain with an example.
# Ans: parameterized queries is a safe way to execute SQL query. f-dtrings might create syntax error in SQL that's why we should use parameterized queries.
# Ex.: cursor.execute(
#     "DELETE FROM employees WHERE employee_id = ?",
#     ("EMP102",)
# )
# connection.commit()
