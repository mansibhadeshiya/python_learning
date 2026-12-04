# Main practical challenge – Employee Management System (Advanced)
# Task 1 – Create Employee class (4 marks)
class Employee:
    company_name = 'ABC tech'
    def __init__(self, employee_name, employee_id, department, salary, experience):
        self.employee_name = employee_name
        self.employee_id = employee_id
        self.department = department
        self.salary = salary
        self.experience = experience

    @classmethod
    def change_company_name(cls, new_name):
        cls.company_name = new_name
    @staticmethod
    def is_valid_salary(salary):
        return salary > 0

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if not Employee.is_valid_salary(value):
            raise ValueError("Salary must be greater than zero")
        self.__salary = value

    def calculate_annual_salary(self):
        return self.salary * 12
    def calculate_bonus(self):
        if self.experience >= 5:
            bonus_rate = 20
        elif self.experience >= 3:
            bonus_rate = 15
        elif self.experience >= 1:
            bonus_rate = 10
        else:
            bonus_rate = 5
        return self.salary * bonus_rate / 100
    def display_details(self):
        annual_salary = self.calculate_annual_salary()
        bonus = self.calculate_bonus()

        print("====Employee details====")
        print("Company Name: ", self.company_name)
        print("Employee Name: ", self.employee_name)
        print("Employee id: ", self.employee_id)
        print("Department: ", self.department)
        print("Experience: ", self.experience)
        print("Monthly Salary:", self.salary)
        print("Annual Salary:", annual_salary)
        print("Bonus:", bonus)
        print("Annual Salary with Bonus:", annual_salary + bonus)
        print("========================")

employee1 = Employee('Alex','EMP101','IT',80000,5)
employee2 = Employee('Priya','EMP102','HR',45000,4)
employee3 = Employee('Rahul','EMP103','Finance',30000,2)
for employee in [employee1, employee2, employee3]:
    employee.display_details()
Employee.change_company_name('New Tech')
print("Updated company name: ", Employee.company_name)
print("Valid salary:", Employee.is_valid_salary(30000))
print("Invalid salary:", Employee.is_valid_salary(-5000))
employee1.salary = 85000
employee1.display_details()
try:
    employee2.salary = -5
except ValueError as error:
    print("Error: ", error)
else:
    employee2.display_details()

# Exercise 1 – Student Result Management
class Student:
    def __init__(self, student_name, marks):
        self.student_name = student_name
        self.marks = marks
    @staticmethod
    def is_valid_marks(marks):
        return (0 <= marks <= 100)
    @property
    def marks(self):
        return self.__marks
    @marks.setter
    def marks(self, new_marks):
        if not Student.is_valid_marks(new_marks):
            raise ValueError("Marks must be between 0 to 100")
        self.__marks = new_marks
    def display_result(self):
        print("Student name: ", self.student_name)
        print("Student marks: ", self.marks)
        print("====================")
try:
    student1 = Student('Alex', 85)
except ValueError as err:
    print('Error: ', err)
else:
    student1.display_result()
try:
    student2 = Student('Rahul', 110)
except ValueError as err:
    print('Error: ', err)
else:
    student2.display_result()
student1.marks = 95
student1.display_result()

# Exercise 2 – Bank Account Management
class BankAccount:
    def __init__(self, account_name, account_number, balance):
        self.account_name = account_name
        self.account_number = account_number
        self.balance = balance
    @staticmethod
    def is_valid_amount(amount):
        return amount > 0
    @property
    def balance(self):
        return self.__balance
    @balance.setter
    def balance(self, new_balance):
        if new_balance < 0:
            raise ValueError("Balance cannot be negative")
        self.__balance = new_balance
    def deposit(self, amount):
        if BankAccount.is_valid_amount(amount):
            self.__balance += amount
        else:
            raise ValueError("Deposit amount must be greater than 0.")
    def withdraw(self, amount):
        if not BankAccount.is_valid_amount(amount):
            raise ValueError("Withdrawal must be greater than zero")

        if amount > self.balance:
            raise ValueError("Insufficient balance")

        self.balance -= amount
account1 = BankAccount("Alex", "A101", 10000)
account1.deposit(5000)
account1.withdraw(2000)
print("Account Holder:", account1.account_name)
print("Current Balance:", account1.balance)

# Exercise 3 – Product Inventory Management
class Product:
    store_name = 'Chacha store'
    def __init__(self, product_name, price, quantity):
        self.product_name = product_name
        self.price = price
        self.quantity = quantity
    @classmethod
    def change_store_name(cls, new_name):
        cls.store_name = new_name
    @staticmethod
    def is_valid_price(price):
        return price > 0
    @property
    def price(self):
        return self.__price
    @price.setter
    def price(self, new_price):
        if Product.is_valid_price(new_price):
            self.__price = new_price
        else:
            raise ValueError("Price must be greater than 0.")
    def calculate_total_value(self):
        return self.__price * self.quantity
Product.change_store_name('New Chacha & sons')
product1 = Product('Abc', 100, 5)
product2 = Product('Abcd', 100, 5)
print("Product:", product1.product_name)
print("Inventory Value:", product1.calculate_total_value())
try:
    product1.price = 90
    print("Updated price:", product1.price)
except ValueError as err:
    print("Error:", err)
try:
    product2.price = -10
except ValueError as err:
    print("Error:", err)

# Day 18 assessment
# 1. What is the difference between an instance method, class method, and static method? Give an example of each. (10 marks)
# Answer: instance method works with indiviual object & its first parameter is self. 
# class method works with class level data& its first parameter is cls & class method annoted by @classmethod. 
# Static method is a utility method it doesn't receive self or cls and it is annoted by @staticmethod. 
# Ex.:def __init__(self, product_name, price, quantity):
#         self.product_name = product_name
#         self.price = price
#         self.quantity = quantity
#     @classmethod
#     def change_store_name(cls, new_name):
#         cls.store_name = new_name
#     @staticmethod
#     def is_valid_price(price):
#         return price > 0
# Here __init__ is instance method, change_store_name is a class method & is_valid_price is a static method.

# 2. What is the purpose of the @classmethod decorator? What does cls represent? (10 marks)
# Answer: the purpose of the @classmethod decorator is to define method as class method. cls represent the class object.

# 3. What is encapsulation in Python? Explain public, protected, and private naming conventions. (10 marks)
# Answer: Encapsulation means grouping data and related methods inside a class and controlling how that data is accessed or modified.
# Python naming conventions:
# Attribute	Example	Meaning
# Public	name	Normal public access
# Protected convention	_salary	Intended for internal/subclass use
# Private name-mangled	__balance	Name-mangled to discourage direct access

# 4. What is the purpose of @property and @salary.setter? Explain with an example. (10 marks)
# Answer: the purpose of @property and @salary.setter is getter & setter of a property. A property allows you to access a method like an attribute while controlling how values are read or updated.
# Ex.:@property
#     def price(self):
#         return self.__price
#     @price.setter
#     def price(self, new_price):
#         if Product.is_valid_price(new_price):
#             self.__price = new_price
#         else:
#             raise ValueError("Price must be greater than 0.")
        
# 5. What is the difference between @staticmethod and @classmethod? When would you use each? (10 marks)
# Answer: @classmethod works with class level data & its first parameter is cls which represent the class object. But in @staticmethod, there are no paramters like self or cls.
# @classmethod is used when we want to access/ update class level data. @staticmethod is used when we want to use utility or validation methods.