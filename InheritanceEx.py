# Main practical challenge – Employee Role Management System
# Task 1 – Create parent Employee class (4 marks)
class Employee:
    def __init__(self, employee_name, employee_id, department, salary):
        self.employee_name = employee_name
        self.employee_id = employee_id
        self.department = department
        self.salary = salary
    def display_details(self):
        print("====Employee Report====")
        print("Employee Name: ", self.employee_name)
        print("Employee id: ", self.employee_id)
        print("Department: ", self.department)
        print("Salary: ", self.salary)
    def calculate_annual_salary(self):
        return self.salary * 12
    def work(self):
        print("Employee performs assigned work.")

# Task 2 – Create Developer child class (4 marks)
class Developer(Employee):
    def __init__(self, employee_name, employee_id, department, salary, programming_language):
        super().__init__(employee_name, employee_id, department, salary)
        self.programming_language = programming_language
    def work(self):
        print("Developer writes code using Python.")
    def display_details(self):
        super().display_details()
        print("Programming Language: ", self.programming_language)

# Task 3 – Create Manager child class (4 marks)
class Manager(Employee):
    def __init__(self, employee_name, employee_id, department, salary, team_size):
        super().__init__(employee_name, employee_id, department, salary)
        self.team_size = team_size
    def work(self):
        print("Manager manages the team.")
    def calculate_bonus(self):
        return self.salary * 0.2
    def display_details(self):
        super().display_details()
        print("Team Size:", self.team_size)

# Task 4 – Create Tester child class (4 marks)
class Tester(Employee):
    def __init__(self, employee_name, employee_id, department, salary, testing_tool):
        super().__init__(employee_name, employee_id, department, salary)
        self.testing_tool = testing_tool
    def work(self):
        print("Tester tests applications using Selenium.")
    def calculate_bonus(self):
        return self.salary * 0.1
    def display_details(self):
        super().display_details()
        print("Testing Tool:", self.testing_tool)

developer = Developer('Alex', 'EMP101', 'IT', 80000, 'Python')
manager = Manager('Priya','EMP102','Management', 90000, 8)
tester = Tester('Rahul','EMP103','QA',45000,'Selenium')
employees = [developer, manager, tester]
for emp in employees:
    emp.display_details()
    print("Annual salary: ", emp.calculate_annual_salary())
    emp.work()
    print("Is inherit from Employee: ", isinstance(emp, Employee))
print("Manager Bonus: ", manager.calculate_bonus())
print("Tester Bonus: ", tester.calculate_bonus())

# Exercise 1 – Vehicle Management System
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def display_details(self):
        print("Brand: ", self.brand)
        print("Model: ", self.model)
    def start(self):
        print("Vehicle is starting.")
class Car(Vehicle):
    def __init__(self, brand, model, number_of_doors):
        super().__init__(brand, model)
        self.number_of_doors = number_of_doors
    def start(self):
        print("Car engine started.")
class Bike(Vehicle):
    def __init__(self, brand, model, engine_capacity):
        super().__init__(brand, model)
        self.engine_capacity = engine_capacity
    def start(self):
        print("Bike engine started.")
car = Car("Audi",'abc',4)
bike = Bike("Honda",'abcd',5000)
car.display_details()
car.start()
bike.display_details()
bike.start()

# Exercise 2 – Shape Area Calculator

class Shape:
    def calculate_area(self):
        pass


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def calculate_area(self):
        return self.length * self.width


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def calculate_area(self):
        return self.side * self.side


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return 3.14 * self.radius * self.radius


shapes = [
    Rectangle(10, 2),
    Square(5),
    Circle(10)
]

for shape in shapes:
    print("Area:", shape.calculate_area())


# Exercise 3 – Payment Management System
class Payment:
    def __init__(self, amount):
        self.amount = amount
    def process_payment(self):
        print("Processing payment.")
class CreditCardPayment(Payment):
    def __init__(self, amount, card_holder):
        super().__init__(amount)
        self.card_holder = card_holder
    def process_payment(self):
        print("Processing credit card payment.")
class UPIPayment(Payment):
    def __init__(self, amount, upi_id):
        super().__init__(amount)
        self.upi_id = upi_id
    def process_payment(self):
        print("Processing UPI payment.")
payment1 = CreditCardPayment(1000,'Abc')
payment2 = UPIPayment(1000,'abc101')
payment1.process_payment()
payment2.process_payment()

# Day 19 assessment
# 1. What is inheritance in Python? Explain parent and child classes with an example. (10 marks)
# Answer: Inheritance allows one class to reuse the attributes and methods of another class.
# - Parent class: The class whose functionality is inherited.
# - Child class: The class that inherits functionality from the parent.
# Ex:class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
#     def display_details(self):
#         print("Name:", self.name)
#         print("Salary:", self.salary)
# class Developer(Employee):
#     def show_role(self):
#         print("Role: Software Developer")
# developer1 = Developer("Alex", 80000)
# developer1.display_details()
# developer1.show_role()

# 2. What is the purpose of the super() function? Explain with an example. (10 marks)
# Answer: The super() function allows a child class to call methods from its parent class.
# It is commonly used inside a child class constructor to initialize parent attributes.
# Ex: class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
# class Developer(Employee):
#     def __init__(self, name, salary, programming_language):
#         super().__init__(name, salary)
#         self.programming_language = programming_language

# 3. What is method overriding? How is it different from method overloading? (10 marks)
# Answer: Method overriding: A child class provides its own implementation of a parent method.
# Method overloading: Traditionally, multiple methods with the same name have different parameter lists. Python does not support traditional signature-based method overloading directly. You can achieve similar behavior using default arguments, *args, or other techniques.
# class Calculator:
#     def add(self, a, b=0, c=0):
#         return a + b + c
# calculator = Calculator()
# print(calculator.add(10, 20))
# print(calculator.add(10, 20, 30))

# 4. Explain the four types of inheritance in Python with examples. (10 marks)
# Answer: 1. Single inheritance: One child inherits from one parent.
# Employee -> Developer

# 2. Multilevel inheritance: A child class inherits from another child class.
# Employee -> Developer -> SeniorDeveloper

# 3. Multiple inheritance: One child inherits from multiple parent classes.
# TechnicalSkill & LeadershipSkill are parent classes & EngineeringManager will be child class.

# 4. Hierarchical inheritance: Multiple child classes inherit from one parent.
# Employee is a parent class & Developer, Manager, Tester are child classes of Employee class.

# 5. What is polymorphism in Python? Explain how method overriding demonstrates polymorphism. (10 marks)
# Answer: Polymorphism means one interface or method name can behave differently depending on the object using it.
# method overriding does the same as we see in above work() method. Both objects use the same method name, work(), but produce different outputs. That's polymorphism!
# class Developer:
#     def work(self):
#         print("Developer writes code")
# class Tester:
#     def work(self):
#         print("Tester tests applications")
# employees = [Developer(), Tester()]
# for employee in employees:
#     employee.work()