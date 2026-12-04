# Main challenge – Employee Management System Using OOP
# Task 1 – Create Employee class (4 marks)
class Employee:
    company_name = "ABC Technologies"
    def __init__(self, name, employee_id, department, salary, experience):
        self.name = name
        self.employee_id = employee_id
        self.department = department
        self.salary = salary
        self.experience = experience
    def display_details(self):
        print("\n===== EMPLOYEE REPORT =====")
        annual_salary = self.calculate_annual_salary()
        bonus = self.calculate_bonus()
        print("Company Name: ", self.company_name)
        print("Employee Name: ", self.name)
        print("Employee Id: ", self.employee_id)
        print("Department: ", self.department)
        print("Experience: ", self.experience)
        print("Monthly Salary: ", self.salary)
        print("Annual Salary:", annual_salary)
        print("Bonus:", bonus)
        print("Annual Salary with Bonus:", annual_salary + bonus)
        print("==========================")
    def calculate_annual_salary(self):
        return self.salary * 12
    def calculate_bonus(self):
        current_bonus = 0
        if self.experience >= 5:
            current_bonus = 20
        elif self.experience >= 3:
            current_bonus = 15
        elif self.experience >= 1:
            current_bonus = 10
        else:
            current_bonus = 5
        return int(self.salary * current_bonus / 100)

# Task 2 – Create employee objects (3 marks)
employee1 = Employee('Alex', 'EMP101', 'IT', 80000, 5)
employee2 = Employee('Priya', 'EMP102', 'HR', 45000, 4)
employee3 = Employee('Rahul', 'EMP103', 'IT', 30000, 2)

# Task 5 – Employee report (5 marks)
employee1.display_details()
employee2.display_details()
employee3.display_details()

# Exercise 1 – Student Management System
class Student:
    def __init__(self, name, roll_number, course, marks):
        self.name = name
        self.roll_number = roll_number
        self.course = course
        self.marks = marks
    def display_details(self):
        print("Student Name: ", self.name)
        print("Roll Number: ", self.roll_number)
        print("Course: ", self.course)
        print("Marks: ", self.marks)
        print("Grade: ", self.calculate_grade())
        print("===================")
    def calculate_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 40:
            return "D"
        else:
            return "Fail"
student1 = Student('Alex', 1, 'Maths', 80)
studednt2 = Student('Priya', 2, 'Gujarati', 93)
student3 = Student('Rahul', 3, 'Science', 70)
student1.display_details()
studednt2.display_details()
student3.display_details()

# Exercise 2 – Bank Account Management
class BankAccount:
    def __init__(self, name, account_number, balance):
        self.name = name
        self.account_number= account_number
        self.balance = balance
    def deposit(self, amount):
        if amount > 0:
            print("Deposit: ", amount)
            self.balance = self.balance + amount
            return self.balance
        raise ValueError("Amount must be greater than 0")
    def withdraw(self, amount):
        if amount > 0:
            if amount <= self.balance:
                print("Withdraw: ", amount)
                self.balance = self.balance - amount
                return self.balance
            raise ValueError("Amount cannot exceed available balance")
        raise ValueError("Amount must be greater than 0")
    def display_balance(self):
        print("Account Holder: ", self.name)
        print("Account Number: ", self.account_number)
        print("Current Balance: ", self.balance)
        print('===============')
account1 = BankAccount("Alex", 'a1s1', 10000)
account1.display_balance()
account1.deposit(5000)
account1.withdraw(2000)
account1.display_balance()

# Exercise 3 – Product Inventory Management
class Product:
    def __init__(self, product_name, product_id, price, quantity):
        self.product_name = product_name
        self.product_id = product_id
        self.price = price
        self.quantity = quantity
    def calculate_total_value(self):
        return self.price * self.quantity
    def update_quantity(self, new_quantity):
        if new_quantity < 0:
            raise ValueError("Quantity cannot be negative")
        self.quantity = new_quantity
        print("New quantity:", self.quantity)
    def display_product(self):
        print("Product name: ", self.product_name)
        print("Product id: ", self.product_id)
        print("Price: ", self.price)
        print("Quantity: ", self.quantity)
        print("Inventory Value: ", self.calculate_total_value())
        print("====================")
product1 = Product('Tooth Paste', 'P1', 100, 10)
product2 = Product('Tooth Brush', 'P2', 20, 50)
product3 = Product('Mouth Wash', 'P3', 30, 10)
product3.update_quantity(20)
product1.display_product()
product2.display_product()
product3.display_product()

# Day 17 assessment
# 1. What is a class in Python? Explain with an example. (10 marks)
# Answer: A class defines the structure. Like Employee is a class.
# we can define class using "class" keyword as below.
# class Employee:
#     pass
# 2. What is an object? How do you create an object from a class? (10 marks)
# Answer: an object represents an individual employee/ entity. we can create an object using class instance.
# employee1 = Employee()
# Here employee1 is an object of class Employee.
# 3. What is the purpose of the __init__() constructor? (10 marks)
# Answer: The __init__() constructor initializes an object's attributes when it is created.
# Ex. class Employee:
#         def __init__(self):
#             pass
# 4. What is the difference between instance attributes and class attributes? (10 marks)
# Answer: Instance attributes has Different values for each object. It is usually defined in __init__() constructor.
# Class attributes Shared attributes defined at the class level.
# company_name is the class attribute where department is an instance attribute in above Employee code.
# 5. What is the purpose of the self keyword in Python? (10 marks)
# Answer: self refers to the current object.
# Ex: self.name = name
# Here self.name is the object's attribute.