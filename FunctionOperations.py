# Function Operations
# Main challenge – Employee Salary Management System

def get_employee_details():
   employee_name = input("Employee Name: ").strip()
   department = input("Department: ").strip()
   monthly_salary = int(input("Monthly Salary: ").strip())
   monthly_deduction = int(input("Monthly Deduction: ").strip())
   return employee_name, department, monthly_salary, monthly_deduction

def calculate_annual_salary():
   return monthly_salary * 12

def calculate_bonus():
   current_bonus = 0
   if monthly_salary >= 100000:
      current_bonus = 20
   elif monthly_salary >= 60000:
      current_bonus = 15
   elif monthly_salary >= 30000:
      current_bonus = 10
   else:
      current_bonus = 5
   return int(monthly_salary * current_bonus / 100)

def calculate_net_salary():
   return monthly_salary + calculate_bonus() - monthly_deduction

def calculate_annual_net_salary():
   return calculate_net_salary() * 12

def display_employee_report(employee_name, department="IT", monthly_salary=0, monthly_deduction=0):
   if monthly_salary <= 0:
        print("Monthly salary must be greater than zero.")
   elif monthly_deduction < 0:
        print("Deduction cannot be negative.")
   elif monthly_deduction > monthly_salary + calculate_bonus():
        print("Deduction cannot exceed salary plus bonus.")
   else:
        print("===== EMPLOYEE SALARY REPORT =====")
        print("Employee Name: ", employee_name)
        print("Department: ", department)
        print("Monthly Salary: ", monthly_salary)
        print("Monthly Bonus: ", calculate_bonus())
        print("Monthly Deduction: ", monthly_deduction)
        print("Monthly Net Salary: ", calculate_net_salary())
        print("Annual Salary: ", calculate_annual_salary())
        print("Annual Net Salary: ", calculate_annual_net_salary())

employee_name, department, monthly_salary, monthly_deduction = get_employee_details()
display_employee_report(employee_name, department, monthly_salary, monthly_deduction)

# Exercise 1 – Calculator Using Functions
num1 = int(input("Enter first number: ").strip())
num2 = int(input("Enter second number: ").strip())
def add(num1, num2):
    return num1 + num2
def substract(num1, num2):
    return num1 - num2
def multiply(num1, num2):
    return num1 * num2
def divide(num1, num2):
    if num2 == 0:
        return "Error: Division by zero"
    return num1 / num2
print("Addition: ", add(num1, num2))
print("Substraction: ", substract(num1, num2))
print("Multiplication: ", multiply(num1, num2))
print("Division: ", divide(num1, num2))

# Exercise 2 – Student Grade Calculator
def calculate_grade(student_marks):
    if student_marks < 0 or student_marks > 100:
        return "Invalid Marks"
    elif student_marks >= 90:
        return "A+"
    elif student_marks >= 80:
        return "A"
    elif student_marks >= 70:
        return "B"
    elif student_marks >= 60:
        return "C"
    elif student_marks >= 35:
        return "D"
    else:
        return "Fail"
student_name = input("Student name: ").strip()
student_marks = int(input("Marks: ").strip())
grade = calculate_grade(student_marks)
print("Student Name: ", student_name)
print("Grade: ", grade)

# Exercise 3 – Employee Experience Calculator
def calculate_experience(joining_year, current_year):
   return current_year - joining_year
def classify_exp(experience):
   if experience < 2:
      return "Junior"
   elif experience <= 4:
      return "Mid-Level"
   elif experience <= 9:
      return "Senior"
   else:
      return "Expert"
employee_name = input("Employee Name: ").strip()
joining_year = int(input("Joining Year: ").strip())
current_year = int(input("Current Year: ").strip())
if joining_year > current_year:
    print("Invalid joining year")
experience = calculate_experience(joining_year, current_year)
print(f"Experience: {experience} years")
print("Designation: ", classify_exp(experience))

# Day 11 assessment
# Q1. What is the output?
# def greet():    
#     print("Hello Python")
# greet()
# Answer: Hello Python

# Q2. What is the difference between print() and return in a function?
# Answer: print() will print log in terminal and return will return value to function call.

# Q3. What is the output?
# def calculate(a, b):    
#     return a + b
# result = calculate(10, 20)
# print(result)
# Answer: 30

# Q4. What is the output?
# def employee(name, department="IT"):    
#     print(name, department)
# employee("Alex")
# Answer: Alex IT

# Q5. What will happen when you execute this code?
# def test():    
#     message = "Hello"    
#     print(message)
# test()
# print(message)
# Explain why?
# Answer: It will first print "Hello" then It will give error: 'message' is not defined because message is a local variable and can't access it globally.
