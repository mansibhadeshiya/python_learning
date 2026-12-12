import sqlite3
import datetime
# Main practical challenge – Advanced Employee Management System
# Task 1 – Database and table setup (3 marks)
class EmployeeDatabase:
    def __init__(self):
        self.connection = sqlite3.connect("company.db")
        self.connection.execute("PRAGMA foreign_keys=ON")
        self.cursor = self.connection.cursor()
        self.create_tables()
    def create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS departments (
                department_id INTEGER PRIMARY KEY AUTOINCREMENT,
                department_name TEXT NOT NULL UNIQUE
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                employee_id TEXT PRIMARY KEY,
                employee_name TEXT NOT NULL,
                department_id INTEGER,
                experience INTEGER,
                monthly_salary REAL,
                FOREIGN KEY (department_id)
                REFERENCES departments(department_id)
            )
        """)
        print("Tables created successfully.")
        self.connection.commit()
    def add_department(self,department_name):
        try:
            self.cursor.execute("INSERT INTO departments (department_name) VALUES (?)",
                                (department_name,)
                                )
            self.connection.commit()
            print("Department added successfully.")
        except sqlite3.IntegrityError as err:
            print("Error: ", err)
    def display_departments(self):
        self.cursor.execute("SELECT * FROM departments")
        records = self.cursor.fetchall()
        for record in records:
            print(record)
    def is_employee_exists(self,employee_id):
        self.cursor.execute("SELECT * FROM employees WHERE employee_id = ?", (employee_id,))
        records = self.cursor.fetchone()
        return True if records else False
    # Task 2 – Employee CRUD operations (4 marks)
    def add_employee(self,employee_id,employee_name,department_id,experience,monthly_salary):
        try:
            if self.is_employee_exists(employee_id):
                raise ValueError("Employee already exists.")
            if monthly_salary <= 0:
                raise ValueError("Salary must be greater than zero.")
            try:
                self.cursor.execute("INSERT INTO employees VALUES (?,?,?,?,?)",
                                (employee_id,employee_name,department_id,experience,monthly_salary)
                                )
                self.connection.commit()
                print("Employee added successfully.")
            except sqlite3.IntegrityError as err:
                print("Error: ", err)
        except ValueError as err:
            print("Error: ", err)
    def display_employees(self):
        self.cursor.execute("SELECT * FROM employees")
        records = self.cursor.fetchall()
        for record in records:
            print(record)
    def update_employee_salary(self,employee_id,new_salary):
        try:
            if not self.is_employee_exists(employee_id):
                raise ValueError("Employee not found.")
            if new_salary <= 0:
                raise ValueError("Salary must be greater than zero.")
            try:
                self.cursor.execute("UPDATE employees SET monthly_salary = ? WHERE employee_id = ?",
                                    (new_salary,employee_id)
                                )
                self.connection.commit()
                print("Employee salary updated successfully.")
            except sqlite3.IntegrityError as err:
                print("Error: ", err)
        except ValueError as err:
            print("Error: ", err)
    def delete_employee(self,employee_id):
        try:
            if not self.is_employee_exists(employee_id):
                raise ValueError("Employee not found.")
            self.cursor.execute("DELETE FROM employees WHERE employee_id = ?",(employee_id,))
            self.connection.commit()
            print("Employee deleted.")
        except ValueError as err:
            print("Error: ", err)
    # Task 3 – Filtering and sorting (4 marks)
    def get_high_salary_employees(self):
        self.cursor.execute("SELECT * FROM employees WHERE monthly_salary > 70000")
        records = self.cursor.fetchall()
        if records:
            print("High salary employees:")
            for record in records:
                print(record)
        else:
            print("No data found")
    def get_department_employees(self,department_id1):
        try:
            self.cursor.execute("""
                SELECT * FROM employees
                WHERE employees.department_id = ?
            """, (department_id1,))
            for record in self.cursor.fetchall():
                print(record)
        except sqlite3.IntegrityError as err:
            print("Error: ", err)
    def sort_employees_by_salary(self):
        self.cursor.execute("SELECT * FROM employees ORDER BY monthly_salary DESC")
        for record in self.cursor.fetchall():
            print(record)
    def search_employee_by_name(self,name):
        self.cursor.execute("SELECT * FROM employees WHERE employee_name LIKE ?",(f"%{name}%",))
        for record in self.cursor.fetchall():
            print(record)
    def get_top_three_employees(self):
        self.cursor.execute("SELECT * FROM employees ORDER BY monthly_salary DESC LIMIT 3")
        for record in self.cursor.fetchall():
            print(record)
    # Task 4 – Employee reports (4 marks)
    def get_employee_report(self):
        self.cursor.execute("""
        SELECT 
            COUNT(*),
            AVG(monthly_salary),
            MAX(monthly_salary),
            MIN(monthly_salary)
        FROM employees
        """)
        result = self.cursor.fetchone()
        print("Total employees: ",result[0])
        print("Average salary: ",result[1])
        print("Highest salary: ",result[2])
        print("Lowest salary: ",result[3])
    def get_department_wise_report(self):
        # self.cursor.execute("""
        #     SELECT
        #         department_id,
        #         COUNT(*),
        #         AVG(monthly_salary)
        #     FROM employees
        #     GROUP BY department_id
        # """)
        self.cursor.execute("""
            SELECT
                departments.department_name,
                COUNT(employees.employee_id),
                AVG(employees.monthly_salary)
            FROM departments
            LEFT JOIN employees
            ON departments.department_id = employees.department_id
            GROUP BY departments.department_id, departments.department_name
        """)
        for record in self.cursor.fetchall():
            print(record)
    # Task 5 – JOIN and testing (5 marks)
    def get_employee_department_details(self):
        self.cursor.execute("""
            SELECT
                employees.employee_id,
                employees.employee_name,
                departments.department_name,
                employees.experience,
                employees.monthly_salary
            FROM employees
            INNER JOIN departments
            ON employees.department_id = departments.department_id
        """)
        for record in self.cursor.fetchall():
            print(record)
    def close_database(self):
        self.connection.close()
employee_database = EmployeeDatabase()
employee_database.add_department('IT')
employee_database.add_department('HR')
employee_database.add_department('Finance')
employee_database.add_department('Admin')
employee_database.add_department('Marketing')
employee_database.display_departments()
employee_database.add_employee('EMP101','Alex',1,6,80000)
employee_database.add_employee('EMP102','Priya',2,3,60000)
employee_database.add_employee('EMP103','Rahul',3,8,90000)
employee_database.add_employee('EMP104','Neha',1,4,75000)
employee_database.add_employee('EMP105','John',4,10,100000)
employee_database.add_employee('EMP106','Meera',5,5,85000)
employee_database.display_employees()
employee_database.update_employee_salary('EMP102',65000)
employee_database.update_employee_salary('EMP111',50000)
employee_database.update_employee_salary('EMP102',0)
employee_database.get_high_salary_employees()
employee_database.get_department_employees(5)
employee_database.get_department_employees(7)
employee_database.sort_employees_by_salary()
employee_database.search_employee_by_name('Neha')
employee_database.search_employee_by_name('abcs')
employee_database.get_top_three_employees()
employee_database.get_employee_report()
employee_database.get_department_wise_report()
employee_database.get_employee_department_details()
employee_database.close_database()

# Exercise 1 – Student Result Database (5 marks)
class Student:
    def __init__(self):
        self.connection = sqlite3.connect("students.db")
        self.connection.execute("PRAGMA foreign_keys=ON")
        self.cursor = self.connection.cursor()
        self.create_tables()
    def create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                student_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                course TEXT
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS results (
                result_id INTEGER PRIMARY KEY,
                student_id INTEGER,
                subject TEXT NOT NULL,
                marks INTEGER,
                FOREIGN KEY (student_id)
                REFERENCES students(student_id)
            )
        """)
        self.connection.commit()
    def add_student(self,student_id,name,course):
        try:
            self.cursor.execute("INSERT INTO students VALUES (?,?,?)",
                                    (student_id,name,course)
                                )
            self.connection.commit()
            print("Student added successfully.")
        except sqlite3.IntegrityError as err:
            print("Error: ", err)
    def add_result(self,result_id,student_id,subject,marks):
        try:
            self.cursor.execute("INSERT INTO results VALUES (?,?,?,?)",
                                    (result_id,student_id,subject,marks)
                                )
            self.connection.commit()
            print("Result added successfully.")
        except sqlite3.IntegrityError as err:
            print("Error: ", err)
    def display_student_results(self):
        self.cursor.execute("""
            SELECT
                students.student_id,
                students.name,
                students.course,
                results.subject,
                results.marks
            FROM students
            INNER JOIN results
            ON students.student_id = results.student_id
        """)
        records = self.cursor.fetchall()
        for record in records:
            print(record)
    def get_average_marks(self):
        self.cursor.execute("""
            SELECT 
                students.student_id,
                students.name,
                AVG(results.marks)
            FROM students
            INNER JOIN results
            ON students.student_id = results.student_id
            GROUP BY students.student_id, students.name
        """)
        for record in self.cursor.fetchall():
            print(record)
    def get_highest_marks_students(self):
        self.cursor.execute("""
            SELECT students.student_id, students.name, results.marks
            FROM students
            LEFT JOIN results
            ON students.student_id = results.student_id
            WHERE results.marks > 80 
        """)
        for record in self.cursor.fetchall():
            print(record)
    def close_database(self):
        self.connection.close()
student = Student()
student.add_student(1,'Alex','Python')
student.add_student(2,'Priya','SQL')
student.add_result(101,1,'Basic',85)
student.add_result(102,1,'Syntax',80)
student.add_result(103,2,'Queries',90)
student.display_student_results()
print("============")
student.get_average_marks()
print("============")
student.get_highest_marks_students()
student.close_database()

# Exercise 2 – Product Sales Database (5 marks)
class Product:
    def __init__(self):
        self.connection = sqlite3.connect("products.db")
        self.connection.execute("PRAGMA foreign_keys=ON")
        self.cursor = self.connection.cursor()
        self.create_tables()
    def create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                product_id INTEGER PRIMARY KEY,
                product_name TEXT NOT NULL,
                price INTEGER
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS sales (
                sale_id INTEGER PRIMARY KEY,
                product_id INTEGER,
                quantity INTEGER,
                sale_date TIMESTAMP,
                FOREIGN KEY (product_id)
                REFERENCES products(product_id)
            )
        """)
        self.connection.commit()
    def add_product(self,product_id,product_name,price):
        try:
            self.cursor.execute("INSERT INTO products VALUES (?,?,?)",(product_id,product_name,price))
            self.connection.commit()
        except sqlite3.IntegrityError as err:
            print("Error: ", err)
    def add_sales(self,sale_id,product_id,quantity,sale_date):
        try:
            self.cursor.execute("""
                INSERT INTO sales VALUES (?,?,?,?)
            """, (sale_id,product_id,quantity,sale_date))
            self.connection.commit()
        except sqlite3.IntegrityError as err:
            print("Error: ", err)
    def calculate_total_sales(self):
        self.cursor.execute("SELECT products.price,sales.quantity FROM products INNER JOIN sales ON products.product_id = sales.product_id")
        records = self.cursor.fetchall()
        total = 0
        for record in records:
            total += (record[0] * record[1])
        print("Total sales: ", total)
    def display_product_wise_sales(self):
        self.cursor.execute("""
            SELECT 
                products.product_id,
                products.product_name,
                SUM(sales.quantity) AS total_quantity
            FROM products
            INNER JOIN sales
            ON products.product_id = sales.product_id
            GROUP BY products.product_id, products.product_name
        """)
        for record in self.cursor.fetchall():
            print(record)
    def get_highest_salling_product(self):
        self.cursor.execute("""
            SELECT 
                products.product_id,
                products.product_name,
                SUM(sales.quantity) AS total_quantity
            FROM products
            INNER JOIN sales
            ON products.product_id = sales.product_id
            GROUP BY products.product_id, products.product_name
            ORDER BY total_quantity DESC
            LIMIT 1
        """)
        result = self.cursor.fetchone()
        if result:
            print("Highest-selling product:", result[1])
            print("Total quantity:", result[2])
        else:
            print("No sales found.")
    def close_database(self):
        self.connection.close()
product = Product()
product.add_product(1,'a',10)
product.add_product(2,'b',20)
product.add_sales(101,1,5,datetime.datetime.now().timestamp())
product.add_sales(102,1,10,datetime.datetime.now().timestamp())
product.add_sales(103,2,20,datetime.datetime.now().timestamp())
product.calculate_total_sales()
print("============")
product.display_product_wise_sales()
print("============")
product.get_highest_salling_product()

# Day 23 assessment – 50 marks
# 1. Explain the difference between WHERE and HAVING, with examples.
# Ans: WHERE filters individual rows before grouping. HAVING filters grouped results after GROUP BY.
# Ex:cursor.execute(
#     "SELECT * FROM employees WHERE monthly_salary > ?",
#     (70000,)
# )
# cursor.execute("""
#     SELECT department, AVG(monthly_salary)
#     FROM employees
#     GROUP BY department
#     HAVING AVG(monthly_salary) > ?
# """, (70000,))

# 2. Explain GROUP BY and aggregate functions with examples.
# Ans: GROUP BY creates groups based on common column values. Aggregate functions calculate values across multiple records.
# Function	Purpose
# COUNT()	Count records
# SUM()	Calculate total
# AVG()	Calculate average
# MAX()	Find maximum
# MIN()	Find minimum
# Ex: cursor.execute("""
#     SELECT department, COUNT(*), AVG(monthly_salary)
#     FROM employees
#     GROUP BY department
# """)
# cursor.execute("""
#     SELECT
#         COUNT(*),
#         AVG(monthly_salary),
#         MAX(monthly_salary),
#         MIN(monthly_salary)
#     FROM employees
# """)
# result = cursor.fetchone()
# print("Total employees:", result[0])
# print("Average salary:", result[1])
# print("Highest salary:", result[2])
# print("Lowest salary:", result[3])

# 3. What is a primary key and foreign key? Explain with an employee and department example.
# Ans: primary key and foreign key are used for table relation. we can join tables using these keys.
# Ex: cursor.execute("""
#     CREATE TABLE IF NOT EXISTS departments (
#         department_id INTEGER PRIMARY KEY,
#         department_name TEXT NOT NULL
#     )
# """)
# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS employees (
#         employee_id TEXT PRIMARY KEY,
#         employee_name TEXT NOT NULL,
#         department_id INTEGER,
#         monthly_salary REAL,
#         FOREIGN KEY (department_id)
#         REFERENCES departments(department_id)
#     )
# """)

# 4. Explain the difference between INNER JOIN and LEFT JOIN with examples.
# Ans: INNER JOIN: Returns records with matching values in both tables.
# LEFT JOIN: Returns all records from the left table and matching records from the right table. Unmatched right-side values are NULL.
# Ex:cursor.execute("""
#     SELECT
#         employees.employee_id,
#         employees.employee_name,
#         departments.department_name,
#         employees.monthly_salary
#     FROM employees
#     INNER JOIN departments
#     ON employees.department_id = departments.department_id
# """)

# 5. What is the purpose of ORDER BY, LIMIT, and LIKE in SQL? Give examples.
# Ans: ORDER BY is used for sorting. LIMIT restricts the number of returned records. LIKE is used to search matching text patterns.
# Ex: cursor.execute("""
#     SELECT * FROM employees
#     ORDER BY monthly_salary DESC
#     LIMIT 3
# """)
# cursor.execute(
#     "SELECT * FROM employees WHERE employee_name LIKE ?",
#     ("A%",)
# )