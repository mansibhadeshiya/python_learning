# Main Practical Challenge 9. Employee Management and Payroll System
# Task 1 – Create an abstract Employee class (4 marks)
from abc import ABC, abstractmethod
import math
class Employee(ABC):
    def __init__(self,employee_id,employee_name,department):
        self.employee_id =employee_id
        self.employee_name = employee_name
        self.department = department
    @abstractmethod
    def calculate_salary(self):
        pass
    def display_details(self):
        print("Employee Id: ", self.employee_id)
        print("Employee Name: ", self.employee_name)
        print("Department: ", self.department)
# Task 2 – Create Developer and Manager classes (4 marks)
class Developer(Employee):
    def __init__(self, employee_id, employee_name, department, monthly_salary, experience):
        super().__init__(employee_id, employee_name, department)
        self.monthly_salary = monthly_salary
        self.experience = experience
    def calculate_bonus(self):
        return self.monthly_salary * 0.1 if self.experience >= 5 else 0
    def calculate_salary(self):
        return self.monthly_salary + self.calculate_bonus()
class Manager(Employee):
    def __init__(self, employee_id, employee_name, department,monthly_salary,team_size):
        super().__init__(employee_id, employee_name, department)
        self.monthly_salary = monthly_salary
        self.team_size = team_size
    def calculate_bonus(self):
            return self.monthly_salary * 0.2
    def calculate_salary(self):
        return self.monthly_salary + self.calculate_bonus()
# Task 3 – Create a Payroll class using composition (4 marks)
class Payroll():
    def __init__(self, employee):
        self.employee = employee
    def calculate_payroll(self):
        return self.employee.calculate_salary()
    def display_payroll_report(self):
        print("\n===== PAYROLL REPORT =====")
        self.employee.display_details()
        print(f"Monthly Salary: ₹{self.employee.monthly_salary:,.2f}")
        print(f"Bonus: ₹{self.employee.calculate_bonus():,.2f}")
        total_salary = self.calculate_payroll()
        print(f"Total Salary: ₹{total_salary:,.2f}")
# Task 4 – Implement multiple inheritance (4 marks)
class Performance():
    def calculate_performance_bonus(self):
        return 1000
class Attendance():
    def calculate_attendance_bonus(self):
        return 500
class SeniorDeveloper(Developer, Performance, Attendance):
    def calculate_salary(self):
        return super().calculate_salary() + self.calculate_performance_bonus() + self.calculate_attendance_bonus()
print(SeniorDeveloper.mro())
# Task 5 – Test your application (4 marks)
developer1 = Developer('EMP101','Alex','IT',80000,6)
developer2 = Developer('EMP102','Priya','IT',60000,3)
manager1 = Manager('EMP103','Rahul','HR',90000,5)
manager2 = Manager('EMP104','Neha','Finance',75000,3)
senior_dev1 = SeniorDeveloper('EMP105','John','IT',100000,8)
employees = [
    developer1,
    developer2,
    manager1,
    manager2,
    senior_dev1
]
for employee in employees:
    payroll = Payroll(employee)
    payroll.display_payroll_report()

# Exercise 1: Vehicle Rental System
class Vehicle(ABC):
    @abstractmethod
    def calculate_rent(self,days):
        pass
    def display_vehicle(self):
        pass
class Car(Vehicle):
    def calculate_rent(self, days):
        return days * 2000
    def display_vehicle(self):
        return "Car is a Vehicle"
class Bike(Vehicle):
    def calculate_rent(self, days):
        return days * 500
    def display_vehicle(self):
        return "Bike is a Vehicle"
car = Car()
bike= Bike()
print("===============================")
print("Car rent for 5 days: ", car.calculate_rent(5))
print("Bike rent for 5 days: ", bike.calculate_rent(5))
print(car.display_vehicle())
print(bike.display_vehicle())

# Exercise 2: Shape Management System
class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass
class Rectangle(Shape):
    def __init__(self,length,width):
        self.length = length
        self.width = width
    def calculate_area(self):
        return self.length * self.width
class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius
    def calculate_area(self):
        return math.pi * self.radius * self.radius
class Triangle(Shape):
    def __init__(self,base,height):
        self.base = base
        self.height = height
    def calculate_area(self):
        return 0.5 * self.base * self.height
shape_list = [Rectangle(5,10),Circle(5),Triangle(10,5)]
print("===============================")
for shape in shape_list:
    print("Area: ", shape.calculate_area())

# Exercise 3: Notification Management System
class Notification(ABC):
    @abstractmethod
    def send_notification(self,message):
        pass
class EmailNotification(Notification):
    def send_notification(self,message):
        return f"Email Notification: {message}"
class SMSNotification(Notification):
    def send_notification(self,message):
        return f"SMS Notification: {message}"
class PushNotification(Notification):
    def send_notification(self,message):
        return f"Push Notification: {message}"
notification_list = [EmailNotification(),
                     SMSNotification(),
                     PushNotification()]
print("===============================")
for i in notification_list:
    print(i.send_notification('message data'))

# Day 20 Assessment
# 1. What is abstraction in Python? Explain the difference between an abstract class and a normal class.
# Answer: Abstraction means hiding unnecessary details and exposing only the functionality that users need. We use ABC to define Abstarct class. child class must have to implement its abstract methods of abstract class. but it is not necessary for normal class.
# Ex.
# Normal class:
# class Car():
#     pass
# Abstarct class:
# class Vehicle(ABC):
#     pass

# Question 2 – 10 marks
# What is the purpose of ABC and @abstractmethod? Write a small example of an abstract Payment class with a UPI child class.
# Answer: ABC	is a Base class for abstract classes. @abstractmethod Marks a method as abstract.
# class Payment(ABC):
#     @abstractmethod
#     def process_payment(self,amount):
#         pass
# class UPI(Payment):
#     def process_payment(self,amount):
#         print(f"UPI Payment: {amount}")
# payment = UPI()
# payment.process_payment(5000)

# Question 3 – 10 marks
# What is multiple inheritance? Explain with a real-world example and Python code.
# Answer: Multiple inheritance means a child class inherits from more than one parent class.
# class Camera:
#     def take_photo(self):
#         print("Photo captured")
# class MusicPlayer:
#     def play_music(self):
#         print("Play music")
# class SmartPhone(Camera,MusicPlayer):
#     def make_call(self):
#         print("Make a call")
# obj = SmartPhone()
# obj.take_photo()
# obj.play_music()
# obj.make_call()
# print(SmartPhone.mro())

# Question 4 – 10 marks
# What is Method Resolution Order (MRO)? How does Python decide which method to execute when multiple parent classes contain the same method?
# Answer: When a class inherits from multiple parent classes, Python needs to determine which method should be executed first. This order is called Method Resolution Order (MRO). Python uses the C3 linearization algorithm to determine the order.
# Ex. SmartPhone.mro()

# Question 5 – 10 marks
# Explain the difference between inheritance and composition. Give two real-world examples of each and explain when composition is preferable.
# Answer: Inheritance represents is-a relationship where Composition represent has-a relationship.
# In inheritance child inherits parent functionality but in composition class uses another class's object.
# Inheritance creates a parent-child relationship but composition creates a component relationship.
# Examples of Inheritance: Developer is an Employee, UPIPayment is a Payment
# Examples of Composition: Car has an Engine, Payroll has an Employee
# Use composition when a class needs to use the functionality of another class without being that type.
# Prefer composition when it gives you more flexibility and reduces unnecessary inheritance.
