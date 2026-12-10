import json
import csv
import requests
# Main Practical Challenge
# Task 1 – Create Employee class (4 marks)
class Employee:
    def __init__(self,employee_id,employee_name,department,experience,monthly_salary):
        self.employee_id = employee_id
        self.employee_name = employee_name
        self.department = department
        self.experience = experience
        self.monthly_salary = monthly_salary
    def display_details(self):
        print("====Employee Detail====")
        print(f"Employee Id: {self.employee_id}")
        print(f"Employee Name: {self.employee_name}")
        print(f"Department: {self.department}")
        print(f"Experience: {self.experience}")
        print(f"Monthly Salary: {self.monthly_salary}")
    def calculate_annual_salary(self):
        return self.monthly_salary * 12
    def to_dict(self):
        return {
            "employee_id": self.employee_id,
            "employee_name": self.employee_name,
            "department": self.department,
            "experience": self.experience,
            "monthly_salary": self.monthly_salary
        }
# Task 2 – JSON file management (4 marks)
class EmployeeManager:
    def write_employees(self, employees):
        try:
            try:
                with open("employees.json", "r") as file:
                    existing_employees = json.load(file)
            except FileNotFoundError:
                existing_employees = []
            if not isinstance(existing_employees, list):
                raise ValueError("Invalid employee data format.")
            existing_ids = {
                employee["employee_id"]
                for employee in existing_employees
            }
            for employee in employees:
                if employee.employee_id not in existing_ids:
                    employee_data = employee.to_dict()
                    employee_data["annual_salary"] = (
                        employee.calculate_annual_salary()
                    )
                    existing_employees.append(employee_data)
                    existing_ids.add(employee.employee_id)
            with open("employees.json", "w") as file:
                json.dump(existing_employees, file, indent=4)
            print("Employee records saved successfully.")
        except (ValueError, TypeError) as error:
            print("Error:", error)

    def read_employees(self):
        try:
            with open("employees.json", "r") as file:
                employees = json.load(file)
                for employee in employees:
                    print(employee)
        except FileNotFoundError:
            print("Employee file not found.")
        except json.JSONDecodeError:
            print("Invalid JSON file.")

    def search_employees(self, employee_id_given):
        try:
            with open("employees.json", "r") as file:
                employees = json.load(file)
                search_result = [
                    employee for employee in employees
                    if employee["employee_id"] == employee_id_given
                ]
                if search_result:
                    print("Search Output:", search_result)
                else:
                    print("No data found.")
        except FileNotFoundError:
            print("Employee file not found.")
        except json.JSONDecodeError:
            print("Invalid JSON file.")
    # Task 3 – CSV export (4 marks)
    def export_employees_csv(self):
        try:
            with open("employees.json", "r") as file:
                employees = json.load(file)
                fieldnames = [
                    "employee_id",
                    "employee_name",
                    "department",
                    "experience",
                    "monthly_salary",
                    "annual_salary"
                ]
                with open("employees.csv", "w", newline="") as file:
                    writer = csv.DictWriter(
                        file,
                        fieldnames=fieldnames
                    )
                    writer.writeheader()
                    writer.writerows(employees)
                print("CSV exported successfully.")
        except FileNotFoundError:
            print("Employee JSON file not found.")
        except json.JSONDecodeError:
            print("Invalid JSON file.")
# Task 4 – External API integration (4 marks)
def get_data_from_api():
    try:
        response = requests.get("https://jsonplaceholder.typicode.com/users",timeout=10)
        response.raise_for_status()
        users = response.json()
        users = list(users[:5])
        for user in users:
            print(f"User name: ", user["name"])
            print(f"Email: ", user["email"])
            print(f"City: ", user["address"]["city"])
            print("\n")
    except requests.exceptions.ConnectionError:
        print("Connection error")
    except requests.exceptions.Timeout:
        print("Connection timeout")
    except requests.exceptions.HTTPError as err:
        print("Error: ", err)
    except requests.exceptions.RequestException as err:
        print("Request error: ", err)
    except ValueError as err:
        print("Error: ", err)
# Task 5 – Test your application (4 marks)
employee1 = Employee("EMP101","Alex","IT",6,80000)
employee2 = Employee("EMP102","Priya","HR",3,60000)
employee3 = Employee("EMP103","Rahul","Finance",8,90000)
employee4 = Employee("EMP104","Neha","IT",4,75000)
employee5 = Employee("EMP105","John","Admin",10,100000)
employeeManager = EmployeeManager()
employeeManager.write_employees([employee1,employee2,employee3,employee4,employee5])
employeeManager.read_employees()
employeeManager.search_employees('EMP103')
employeeManager.search_employees('EMP108')
employeeManager.export_employees_csv()
get_data_from_api()

# Exercise 1 – Student JSON Management
class Student:
    def __init__(self,student_id,name,course,marks):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.marks = marks
    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "course": self.course,
            "marks": self.marks
        }
    def save_student_records(students):
        try:
            try:
                with open("students.json","r") as file:
                    existing_students = json.load(file)
            except FileNotFoundError:
                existing_students = []
            if not isinstance(existing_students, list):
                raise ValueError("Invalid data format.")
            for student in students:
                existing_students.append(student.to_dict())
            with open("students.json","w") as file:
                json.dump(existing_students, file, indent=4)
            print("Student records save successfully.") 
        except (ValueError, TypeError) as err:
            print("Error: ", err)
    def read_students():
        try:
            with open("students.json","r") as file:
                students = json.load(file)
                for student in students:
                    print(student)
        except FileNotFoundError:
            print("Students file not found.")
        except json.JSONDecodeError:
            print("Invalid JSON file.")
    def search_student(student_id_given):
        try:
            with open("students.json","r") as file:
                students = json.load(file)
                search_result = [
                    student for student in students
                    if student["student_id"] == student_id_given
                ]
                if search_result:
                    print("Searched students: ", search_result)
                else:
                    print(f"{student_id_given} student not found.")
        except FileNotFoundError:
            print("Students file not found.")
        except json.JSONDecodeError:
            print("Invalid JSON file.")
student1 = Student(101,'Alex','Python',90)
student2 = Student(102,'Priya','SQL',85)
student3 = Student(103,'John','PHP',95)
Student.save_student_records([student1,student2,student3])
Student.read_students()
Student.search_student(103)
Student.search_student(109)

# Exercise 2 – Product CSV Management
class Product:
    def __init__(self,product_id,name,price,quantity):
        self.product_id = product_id
        self.name= name
        self.price = price
        self.quantity = quantity
    def to_dict(self):
        return {
            "product_id": self.product_id,
            "name": self.name,
            "price": self.price,
            "quantity": self.quantity
        }
    def calculate_total(self):
        return self.price * self.quantity
def export_products_to_csv(products):
    try:
        existing_data = []
        try:
            with open("products.csv","r",newline="") as file:
                reader = csv.reader(file)
                if reader:
                    for row in reader:
                        existing_data.append(row)
        except FileNotFoundError:
            existing_data = []
        with open("products.csv","w",newline="") as file:
            fieldnames = ["product_id","name","price","quantity","total"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for product in products:
                product_data = product.to_dict()
                product_data["total"] = product.calculate_total()
                writer.writerow(product_data)
        print("Products added to csv file successfully.")
    except FileNotFoundError:
        print("Products csv file not found.")
def read_product_from_csv():
    try:
        with open("products.csv","r",newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("Products csv file not found.")
def calculate_total_inventory():
    try:
        with open("products.csv","r",newline="") as file:
            reader = csv.DictReader(file)
            total_inventory = 0
            for row in reader:
                total_inventory += int(row["total"])
            print("Total Inventory Value: ", total_inventory)
    except FileNotFoundError:
        print("Products csv file not found.")
product1 = Product('P1','Pen',5,50)
product2 = Product('P2','Pencil',2,100)
product3 = Product('P3','Eraser',4,25)
product4 = Product('P4','Sharpner',5,10)
product5 = Product('P5','Marker',10,50)
products = [product1,product2,product3,product4,product5]
export_products_to_csv(products)
read_product_from_csv()
calculate_total_inventory()

# Exercise 3 – API Data Retrieval
def get_posts_from_api():
    try:
        response = requests.get("https://jsonplaceholder.typicode.com/posts",timeout=10)
        response.raise_for_status()
        posts = response.json()
        posts_10 = list(posts[:10])
        for user in posts_10:
            print(f"Post id: ", user["id"])
            print(f"Title: ", user["title"])
            print(f"User id: ", user["userId"])
            print("----------------")
        print("Total post count: ", len(posts))
    except requests.exceptions.ConnectionError:
        print("Connection error")
    except requests.exceptions.Timeout:
        print("Connection timeout")
    except requests.exceptions.HTTPError as err:
        print("Error: ", err)
    except requests.exceptions.RequestException as err:
        print("Request error: ", err)
    except ValueError as err:
        print("Error: ", err)
get_posts_from_api()

# Day 21 Assessment
# 1. What is JSON? Explain the difference between json.dump(), json.dumps(), json.load(), and json.loads().
# Ans:JSON stands for JavaScript Object Notation. It is a lightweight data format used to store and exchange information between applications.
# Ex: {
#     "employee_id": "EMP101",
#     "employee_name": "Alex",
#     "department": "IT",
#     "experience": 6,
#     "monthly_salary": 80000,
#     "is_active": true
# }
# json.dumps() is used to convert	Python object → JSON string
# json.loads() is for	JSON string → Python object
# json.dump() used for Write JSON data to a file
# json.load()	used for Read JSON data from a file

# 2. What is CSV? Explain the difference between csv.reader(), csv.writer(), csv.DictReader(), and csv.DictWriter().
# Ans: CSV stands for Comma-Separated Values. It is a simple file format used to store tabular data.
# Ex:
# employee_id,name,department,salary
# EMP101,Alex,IT,80000
# EMP102,Priya,HR,60000
# EMP103,Rahul,Finance,90000
# csv.writer() Creates a CSV writer to write data in csv file. csv.reader() creates a CSV reader to read data from csv file.
# csv.DictWriter() is useful when you want to write data using dictionary keys. csv.DictReader() is useful to read data using dictionary keys.

# 3. What is an API? Explain the difference between GET and POST requests with real-world examples.
# Ans: API stands for Application Programming Interface. An API allows two applications to communicate with each other.
# GET	requests Retrieve data. for ex.: Get employee details
# POST requests Create data. for Ex.:	Add a new employee
# GET Ex: import requests
# url = "https://jsonplaceholder.typicode.com/users/1"
# response = requests.get(url, timeout=10)
# user = response.json()
# print("Name:", user["name"])
# POST Ex: import requests
# url = "https://jsonplaceholder.typicode.com/posts"
# data = {
#     "title": "Python Learning",
#     "body": "Learning API integration",
#     "userId": 1
# }
# response = requests.post(url, json=data, timeout=10)
# print(response.json())

# 4. What is the requests library? Explain response.status_code, response.json(), response.text, and response.raise_for_status().
# Ans: The requests library allows Python applications to send HTTP requests. It is an external package.
# response.status_code is HTTP status code of response.
# response.json() converts JSON response into Python data.
# response.text gives Response body as text.
# response.raise_for_status() raises an HTTPError when the response has an unsuccessful HTTP status code, generally 4xx or 5xx.

# 5. How do you handle errors when working with external APIs? Explain Timeout, ConnectionError, HTTPError, and RequestException with a Python example.
# Ans: We can use exception handling to manage error handling.
# - Timeout: The server did not respond within the allowed time.
# - ConnectionError: A connection could not be established.
# - HTTPError: The server returned an unsuccessful HTTP status.
# - RequestException: General base exception for request-related errors.
# Ex.: import requests
# url = "https://jsonplaceholder.typicode.com/users/1"
# try:
#     response = requests.get(url, timeout=10)
#     response.raise_for_status()
#     user = response.json()
#     print("User Name:", user["name"])
#     print("Email:", user["email"])
# except requests.exceptions.Timeout:
#     print("Request timed out.")
# except requests.exceptions.ConnectionError:
#     print("Connection failed.")
# except requests.exceptions.HTTPError as error:
#     print("HTTP Error:", error)
# except requests.exceptions.RequestException as error:
#     print("Request failed:", error)
# except ValueError:
#     print("Invalid JSON response.")