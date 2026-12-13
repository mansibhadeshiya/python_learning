import sqlite3
import datetime
# Main practical challenge – Employee Payroll Transaction Management System
# Task 1 – Database setup (4 marks)
class EmployeePayroll:
    def __init__(self):
        self.connection = sqlite3.connect("payroll.db")
        self.connection.execute("PRAGMA foreign_keys=ON")
        self.cursor = self.connection.cursor()
        self.create_tables()
    def create_tables(self):
        try:
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    employee_id INTEGER PRIMARY KEY,
                    employee_name TEXT NOT NULL,
                    email TEXT UNIQUE,
                    monthly_salary REAL CHECK(monthly_salary > 0)
                )
            """)
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS salary_transactions (
                    transaction_id INTEGER PRIMARY KEY,
                    employee_id INTEGER,
                    amount REAL CHECK(amount > 0),
                    transaction_date TEXT NOT NULL,
                    FOREIGN KEY (employee_id)
                    REFERENCES employees(employee_id)
                )
            """)
            self.cursor.execute("""
                CREATE INDEX IF NOT EXISTS idx_employee_name
                ON employees(employee_name)
            """)
            self.cursor.execute("""
                CREATE INDEX IF NOT EXISTS idx_transaction_date
                ON salary_transactions(transaction_date)
            """)
            self.connection.commit()
            print("Tables and indexes created successfully.")
        except sqlite3.Error as err:
            self.connection.rollback()
            print("Error: ", err)
# Task 2 – Employee management (4 marks)
class EmployeeDatabase(EmployeePayroll):
    def __init__(self):
        super().__init__()
    def is_employee_exists(self,employee_id):
        self.cursor.execute("SELECT * FROM employees WHERE employee_id = ?",(employee_id,))
        result = self.cursor.fetchone()
        return True if result else False
    def add_employee(self,employee_id,employee_name,email,monthly_salary):
        try:
            if self.is_employee_exists(employee_id):
                raise ValueError("Employee already exists.")
            if monthly_salary <= 0:
                raise ValueError("Salary must be greater than zero.")
            self.cursor.execute("""
                INSERT INTO employees VALUES (?,?,?,?)
            """, (employee_id,employee_name,email,monthly_salary))
            self.connection.commit()
        except (ValueError,sqlite3.Error) as err:
            print("Error: ", err)
    def display_employees(self):
        try:
            self.cursor.execute("SELECT * FROM employees")
            for record in self.cursor.fetchall():
                print(record)
        except sqlite3.Error as err:
            print("Error: ", err)
    def search_employee(self,search_txt):
        try:
            self.cursor.execute("SELECT * FROM employees WHERE employee_name LIKE ?",(f"%{search_txt}%",))
            for record in self.cursor.fetchall():
                print(record)
        except sqlite3.Error as err:
            print("Error: ", err)
    def update_employee_salary(self,employee_id,new_salary):
        try:
            if not self.is_employee_exists(employee_id):
                raise ValueError("Employee not found.")
            if new_salary <= 0:
                raise ValueError("Salary must be greater than zero.")
            self.cursor.execute("UPDATE employees SET monthly_salary = ? WHERE employee_id = ?",
                                (new_salary,employee_id)
                                )
            self.connection.commit()
        except (ValueError,sqlite3.Error) as err:
            print("Error: ", err)
    def delete_employee(self,employee_id):
        try:
            if not self.is_employee_exists(employee_id):
                raise ValueError("Employee not found.")
            self.cursor.execute("DELETE FROM employees WHERE employee_id = ?",(employee_id,))
            self.connection.commit()
        except (ValueError,sqlite3.Error) as err:
            print("Error: ", err)       
    # Task 3 – Transaction management (5 marks)
    def process_salary_payment(self,transaction_id,employee_id,amount,transaction_date):
        try:
            if not self.is_employee_exists(employee_id):
                raise ValueError("Employee not found.")
            if amount <= 0:
                raise ValueError("Payment amount must be greater than zero.")
            self.cursor.execute("""
                INSERT INTO salary_transactions VALUES (?,?,?,?)
            """, (transaction_id,employee_id,amount,transaction_date))
            self.connection.commit()
        except (ValueError,sqlite3.Error) as err:
            print("Error: ", err)
            self.connection.rollback()
    def display_salary_transactions(self):
        try:
            self.cursor.execute("SELECT * FROM salary_transactions")
            for record in self.cursor.fetchall():
                print(record)
        except (sqlite3.Error) as err:
            print("Error: ", err)
    def get_employee_wise_payments(self):
        try:
            self.cursor.execute("""
                SELECT
                    employees.employee_id,
                    employees.employee_name,
                    COALESCE(SUM(salary_transactions.amount), 0)
                        AS total_paid
                FROM employees
                LEFT JOIN salary_transactions
                ON employees.employee_id = salary_transactions.employee_id
                GROUP BY
                    employees.employee_id,
                    employees.employee_name
            """)
            for record in self.cursor.fetchall():
                print(record)
        except sqlite3.Error as err:
            print("Error:", err)
    def get_employee_total_payments(self,employee_id):
        try:
            if not self.is_employee_exists(employee_id):
                raise ValueError("Employee not found.")
            self.cursor.execute("SELECT amount FROM salary_transactions WHERE employee_id = ?",(employee_id,))
            total = 0
            for record in self.cursor.fetchall():
                total += record[0]
            print("Total payment: ", total)
        except (ValueError,sqlite3.Error) as err:
            print("Error: ", err)
    # Task 4 – Database reports (4 marks)
    def get_total_salary_to_all(self):
        try:
            self.cursor.execute("""
                SELECT COALESCE(SUM(amount), 0)
                FROM salary_transactions
            """)
            result = self.cursor.fetchone()
            print("Total salary paid:", result[0])
        except sqlite3.Error as err:
            print("Error: ", err)
        # try:
        #     self.cursor.execute("SELECT amount FROM salary_transactions")
        #     total = 0
        #     for record in self.cursor.fetchall():
        #         total += record[0]
        #     print("Total payment to all: ", total)
        # except (sqlite3.Error) as err:
        #     print("Error: ", err)
    def get_employee_payments(self,employee_id):
        try:
            if not self.is_employee_exists(employee_id):
                raise ValueError("Employee not found.")
            self.cursor.execute("""
                SELECT
                    employees.employee_id,
                    employees.employee_name,
                    salary_transactions.transaction_id,
                    salary_transactions.amount,
                    salary_transactions.transaction_date
                FROM employees
                INNER JOIN salary_transactions
                ON employees.employee_id = salary_transactions.employee_id
                WHERE employees.employee_id = ?
                ORDER BY salary_transactions.transaction_date DESC
            """,(employee_id,))
            for record in self.cursor.fetchall():
                print(record)
        except (ValueError,sqlite3.Error) as err:
            print("Error: ", err)
    def get_high_and_average_salary(self):
        try:
            self.cursor.execute("""
                SELECT
                    MAX(amount),
                    AVG(amount)
                FROM salary_transactions
            """)
            result = self.cursor.fetchone()
            print("Highest payment:", result[0])
            print("Average payment:", result[1])
        except (sqlite3.Error) as err:
            print("Error: ", err)
    def check_index_name(self):
        self.cursor.execute("""
            EXPLAIN QUERY PLAN
            SELECT *
            FROM employees
            WHERE employee_name = 'Alex';        
        """)
        for record in self.cursor.fetchall():
            print(record)
    def check_index_date(self):
            self.cursor.execute("""
                EXPLAIN QUERY PLAN
                SELECT *
                FROM salary_transactions
                WHERE transaction_date = ?;        
            """, (datetime.datetime.now().isoformat(),))
            for record in self.cursor.fetchall():
                print(record)
    def close_database(self):
        self.connection.close()
# Task 5 – Testing (3 marks)
employee_database = EmployeeDatabase()
employee_database.add_employee(101,'Alex','alex@example.com',80000)
employee_database.add_employee(102,'Priya','priya@example.com',60000)
employee_database.add_employee(103,'Rahul','rahul@example.com',90000)
employee_database.add_employee(104,'Neha','neha@example.com',75000)
employee_database.add_employee(105,'John','john@example.com',100000)
employee_database.add_employee(106,'Priya 1','priya@example.com',50000)
employee_database.add_employee(107,'Priya 1','priya1@example.com',-50000)
employee_database.process_salary_payment(1,101,80000,datetime.datetime.now().isoformat())
employee_database.process_salary_payment(2,104,75000,datetime.datetime.now().isoformat())
employee_database.process_salary_payment(3,102,60000,datetime.datetime.now().isoformat())
employee_database.process_salary_payment(4,112,60000,datetime.datetime.now().isoformat())
employee_database.display_salary_transactions()
employee_database.get_employee_wise_payments()
employee_database.check_index_name()
employee_database.check_index_date()
employee_database.get_total_salary_to_all()
employee_database.get_employee_total_payments(101)
employee_database.get_employee_payments(101)
employee_database.get_high_and_average_salary()
employee_database.display_employees()
employee_database.close_database()

# Exercise 1 – Bank Account Transaction System (5 marks)
class BankDatabase:
    def __init__(self):
        self.connection = sqlite3.connect("bank.db")
        self.cursor = self.connection.cursor()
        self.create_table()
    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS accounts(
                account_id INTEGER PRIMARY KEY,
                account_holder TEXT NOT NULL,
                balance REAL CHECK(balance >= 0)
            )
        """)
        self.connection.commit()
    def create_account(self,account_id,account_holder,balance):
        try:
            self.cursor.execute("""
                INSERT INTO accounts VALUES (?,?,?)
            """,(account_id,account_holder,balance))
            self.connection.commit()
        except sqlite3.Error as err:
            self.connection.rollback()
            print("Error: ", err)
    def is_account_exists(self,account_id):
        self.cursor.execute("SELECT * FROM accounts WHERE account_id = ?",(account_id,))
        result = self.cursor.fetchone()
        return True if result else False
    def get_account_balance(self,account_id):
        balance_now = 0
        try:
            if not self.is_account_exists(account_id):
                raise ValueError("Account not exists.")
            self.cursor.execute("SELECT balance FROM accounts WHERE account_id = ?",(account_id,))
            result = self.cursor.fetchone()
            balance_now = result[0]
        except (ValueError,sqlite3.Error) as err:
            print("Error: ", err)
        return balance_now
    def deposit(self,account_id,deposit_amount):
        try:
            if not self.is_account_exists(account_id):
                raise ValueError("Account not exists.")
            if deposit_amount <= 0:
                raise ValueError("Deposit amount must be greater than 0.")
            self.cursor.execute("""
                UPDATE accounts SET balance = balance + ? WHERE account_id = ?
            """,(deposit_amount,account_id))
            self.connection.commit()
        except (ValueError,sqlite3.Error) as err:
            self.connection.rollback()
            print("Error: ", err)
    def withdraw(self,account_id,withdraw_amount):
        try:
            if not self.is_account_exists(account_id):
                raise ValueError("Account not exists.")
            if withdraw_amount <= 0:
                raise ValueError("Withdraw amount must be greater than 0.")
            if self.get_account_balance(account_id) < withdraw_amount:
                raise ValueError("Not enough balance.")
            self.cursor.execute("""
                UPDATE accounts SET balance = balance - ? WHERE account_id = ?
            """,(withdraw_amount,account_id))
            self.connection.commit()
        except (ValueError,sqlite3.Error) as err:
            self.connection.rollback()
            print("Error: ", err)
    # def transfer_money(self,account_1_id,account_2_id,amount):
    #     try:
    #         if not self.is_account_exists(account_1_id):
    #             raise ValueError("Account_1 not exists.")
    #         if not self.is_account_exists(account_2_id):
    #             raise ValueError("Account_2 not exists.")
    #         if amount <= 0:
    #             raise ValueError("Amount must be greater than 0.")
    #         self.withdraw(account_1_id,amount)
    #         self.deposit(account_2_id,amount)
    #         self.connection.commit()
    #         print("Transaction successful.")
    #     except (ValueError,sqlite3.Error) as error:
    #         self.connection.rollback()
    #         print("Transaction failed:", error)
    def transfer_money(self, account_1_id, account_2_id, amount):
        try:
            if account_1_id == account_2_id:
                raise ValueError("Cannot transfer to the same account.")
            if amount <= 0:
                raise ValueError("Amount must be greater than zero.")
            if not self.is_account_exists(account_1_id):
                raise ValueError("Source account not found.")
            if not self.is_account_exists(account_2_id):
                raise ValueError("Destination account not found.")
            balance = self.get_account_balance(account_1_id)
            if balance < amount:
                raise ValueError("Insufficient balance.")
            # Start one transaction
            self.connection.execute("BEGIN")
            self.cursor.execute("""
                UPDATE accounts
                SET balance = balance - ?
                WHERE account_id = ?
            """, (amount, account_1_id))
            self.cursor.execute("""
                UPDATE accounts
                SET balance = balance + ?
                WHERE account_id = ?
            """, (amount, account_2_id))
            self.connection.commit()
            print("Transaction successful.")
        except (ValueError, sqlite3.Error) as error:
            self.connection.rollback()
            print("Transaction failed:", error)
    def display_balance(self,account_id):
        print("Balance: ", self.get_account_balance(account_id))
    def close_database(self):
        self.connection.close()
bank_database = BankDatabase()
bank_database.create_account(1,"A",20000)
bank_database.create_account(2,"B",10000)
bank_database.transfer_money(1,2,5000)
bank_database.display_balance(1)
bank_database.display_balance(2)
bank_database.transfer_money(1,2,50000)
bank_database.close_database()

# Exercise 2 – Database Indexing Practice (5 marks)
class Products:
    def __init__(self):
        self.connection = sqlite3.connect("products_advanced.db")
        self.cursor = self.connection.cursor()
        self.create_table()
    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS products(
                product_id INTEGER PRIMARY KEY,
                product_name TEXT NOT NULL,
                category TEXT,
                price INTEGER,
                stock INTEGER
            )
        """)
        self.cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_product_name
            ON products(product_name)
        """)
        self.cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_category
            ON products(category)
        """)
        self.connection.commit()
    def check_index_product_name(self,product_name):
        self.cursor.execute("""
            EXPLAIN QUERY PLAN
            SELECT *
            FROM products
            WHERE product_name = ?;
        """,(product_name,))
        for record in self.cursor.fetchall():
            print(record)
    def check_index_category(self,category):
        self.cursor.execute("""
            EXPLAIN QUERY PLAN
            SELECT *
            FROM products
            WHERE category = ?;
        """,(category,))
        for record in self.cursor.fetchall():
            print(record)
    def drop_category_index(self):
        self.cursor.execute("DROP INDEX idx_category;")
        result = self.cursor.fetchall()
        print(result)
    def add_product(self,product_id,product_name,category,price,stock):
        self.cursor.execute("""
            INSERT INTO products VALUES (?,?,?,?,?)
        """,(product_id,product_name,category,price,stock))
        self.connection.commit()
    def close_database(self):
        self.connection.close()
products = Products()
products.add_product(1,'a','Cloths',100,500)
products.add_product(2,'ab','Cloths',150,500)
products.add_product(3,'ac','Cloths',199,500)
products.add_product(4,'ad','Cloths',200,500)
products.add_product(5,'ae','Cloths',250,500)
products.add_product(6,'af','Shoes',100,500)
products.add_product(7,'ag','Shoes',150,500)
products.add_product(8,'ah','Shoes',200,500)
products.add_product(9,'ai','Shoes',250,500)
products.add_product(10,'aj','Shoes',500,500)
products.check_index_category('Cloths')
products.check_index_category('Glasses')
products.check_index_product_name('a')
products.check_index_product_name('bc')
products.drop_category_index()
products.check_index_category('Cloths')
products.close_database()

# Exercise 3 – Database Constraints and Normalization (5 marks)
class CourseManagement:
    def __init__(self):
        self.connection = sqlite3.connect("course_management.db")
        self.connection.execute("PRAGMA foreign_keys=ON")
        self.cursor = self.connection.cursor()
        self.create_tables()
    def create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                student_id INTEGER PRIMARY KEY,
                student_name TEXT NOT NULL,
                email TEXT UNIQUE
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS courses (
                course_id INTEGER PRIMARY KEY,
                course_name TEXT NOT NULL UNIQUE
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS enrollments (
                enrollment_id INTEGER PRIMARY KEY,
                student_id INTEGER NOT NULL,
                course_id INTEGER NOT NULL,
                FOREIGN KEY(student_id)
                    REFERENCES students(student_id),
                FOREIGN KEY(course_id)
                    REFERENCES courses(course_id),
                UNIQUE(student_id, course_id)
            )
        """)
        self.connection.commit()
# To avoids duplicate student and course information UNIQUE is used here.

# Day 24 assessment
# Q1. What is a database transaction? Explain commit() and rollback() with a real-world example.
# Ans: A transaction is a group of database operations treated as one logical unit.
# For example, transferring ₹5,000 from Account A to Account B requires two operations:
# - Deduct ₹5,000 from Account A.
# - Add ₹5,000 to Account B.
# Both operations should succeed & commit(). If one fails, the entire transaction should be rolled back.
# commit(): Save changes permanently
# rollback(): Undo uncommitted changes
# Ex: try:
#     cursor.execute(
#         "UPDATE accounts SET balance = balance - ? WHERE account_id = ?",
#         (5000, 1)
#     )
#     cursor.execute(
#         "UPDATE accounts SET balance = balance + ? WHERE account_id = ?",
#         (5000, 2)
#     )
#     connection.commit()
#     print("Transaction successful.")
# except sqlite3.Error as error:
#     connection.rollback()
#     print("Transaction failed:", error)
# finally:
#     connection.close()

# Q2. Explain ACID properties with examples.
# Ans: ACID describes four important properties of database transactions.
# Property:Meaning:Example
# Atomicity:All operations succeed or none do:Both bank transfer operations
# Consistency:Database remains valid:Account balance cannot be negative
# Isolation:Concurrent transactions don't interfere improperly:Two users transferring money
# Durability:Committed data remains saved:Transaction survives application restart

# Q3. What is a database index? Explain CREATE INDEX, DROP INDEX and EXPLAIN QUERY PLAN.
# Ans: An index helps SQLite find records faster without scanning every row.
# Imagine an employee table containing 100,000 records. Searching by employee ID is faster when the relevant column has an index.
# Create an index:
# CREATE INDEX idx_employee_name
# ON employees(employee_name);
# Check query execution:
# EXPLAIN QUERY PLAN
# SELECT *
# FROM employees
# WHERE employee_name = 'Alex';
# Delete an index:
# DROP INDEX idx_employee_name;

# Q4. Explain the purpose of PRIMARY KEY, FOREIGN KEY, UNIQUE, NOT NULL and CHECK constraints.
# Ans:
# PRIMARY KEY: Uniquely identifies each record
# FOREIGN KEY: Maintains relationships between tables
# UNIQUE: Prevents duplicate values
# NOT NULL: Prevents missing values
# CHECK: Validates a condition

# Q5. Explain 1NF, 2NF and 3NF with a practical employee or student database example.
# Ans: Three normal forms:
# - 1NF: Each column contains atomic values; no repeating groups.
# - 2NF: Must be in 1NF and every non-key attribute must depend on the whole candidate key.
# - 3NF: Must be in 2NF and non-key attributes must not depend transitively on a candidate key.
# Ex: departments table
# department_id	department_name	manager
# 1	IT	Rahul
# 2	HR	John

# employees table
# employee_id	employee_name	department_id
# 101	Alex	1
# 102	Priya	1
# 103	Neha	2