# Main challenge – Employee Salary Validation System
# Task 1 – Accept employee details (4 marks)
def calculate_bonus(monthly_salary, experience):
    bonus_percentage = 10 if experience >= 5 else 5
    return monthly_salary * bonus_percentage / 100
try:
    employee_name = input("Employee name: ").strip()
    employee_id = input("Employee ID: ").strip()
    department = input("Department: ").strip()

    if not employee_name or not employee_id:
        raise ValueError("Name and ID cannot be empty.")

    monthly_salary = int(input("Monthly salary: ").strip())
    experience = int(input("Experience: ").strip())

    if monthly_salary <= 0:
        raise ValueError("Salary must be greater than zero.")

    if experience < 0:
        raise ValueError("Experience cannot be negative.")

    annual_salary = monthly_salary * 12
    bonus = calculate_bonus(monthly_salary, experience)
    annual_salary_bonus = annual_salary + bonus

except ValueError as error:
    print("Input Error:", error)

else:
    print("\n===== EMPLOYEE SALARY REPORT =====")
    print("Employee Name:", employee_name)
    print("Employee ID:", employee_id)
    print("Department:", department)
    print("Monthly Salary:", monthly_salary)
    print("Experience:", experience, "years")
    print("Annual Salary:", annual_salary)
    print("Bonus:", bonus)
    print("Annual Salary with Bonus:", annual_salary_bonus)
    print("Status: Employee details validated successfully.")

# Exercise 1 – Safe Calculator
num_1 = input("Enter number 1: ").strip()
operator = input("Enter operator: ").strip()
num_2 = input("Enter number 2: ").strip()
try:
    num_1 = float(num_1)
    num_2 = float(num_2)
    if operator == '+':
        result = num_1 + num_2
    elif operator == '-':
        result = num_1 - num_2
    elif operator == '*':
        result = num_1 * num_2
    elif operator == '/':
        result = num_1 / num_2
    else:
        raise ValueError("Unsupported operator")
except ValueError as error:
    print("Error: ", error)
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
else:
    print("Result: ", result)

# Exercise 2 – Student Marks Validation
student_name = input("Student name: ").strip()
student_marks = input("Marks: ").strip()
def check_grade(marks):
   if marks >= 90:
      return "A"
   elif marks >= 75:
      return "B"
   elif marks >= 60:
      return "C"
   elif marks >= 40:
      return "D"
   else:
      return "Fail"
try:
    if not student_name:
        raise ValueError("Name cannot be empty")   
    student_marks = int(student_marks)
    if student_marks < 0 or student_marks > 100:
        raise ValueError("Marks must be between 0 and 100")
except ValueError as error:
    print("Error: ", error)
else:
    print("Student:", student_name)
    print("Marks:", student_marks)
    print("Grade: ", check_grade(student_marks))
# Exercise 3 – Safe File Reader
try:
    with open("employees.txt","r") as file:
        content = file.read()
except FileNotFoundError:
    print("File not found")
except PermissionError:
    print("File access permission is denied.")
else:
    print("Employees: ", content)
    lines = content.splitlines()
    print("Total employees:", len(lines))
finally:
    print("File access complete")

# Day 16 assessment
# 1. What is an exception in Python? Explain with an example. (10 marks)
# Answer: exception is an error that occures while a program is running.
# Ex: ValueError, FileNotFoundError, etc.
# 2. What is the difference between try and except? (10 marks)
# Answer: try contains code that might raise an error. except will handle an exception.
# Ex: 
# try:
#     result = 12 / 0
# except ZeroDivisionError:
#     print("cannot divide by 0.")
# 3. What is the purpose of finally? Does it execute when an exception occurs? (10 marks)
# Answer: purpose of finally is to execute code at the end of try except. yes, it execute when an exception occurs.
# 4. What is the difference between raise and except? (10 marks)
# Answer: raise will raise an error while except will handle the error.
# 5. Write a Python program that accepts two numbers and handles ValueError and ZeroDivisionError when performing division. (10 marks)
# Answer:
# num_1 = input("Enter number 1: ").strip()
# num_2 = input("Enter number 2: ").strip()
# try:
#     num_1 = int(num_1)
#     num_2 = int(num_2)
#     result = num_1 / num_2
#     print("Result: ", result)
# except ValueError:
#     print("Error: Enter valid numbers")
# except ZeroDivisionError:
#     print("Error: Cannot divide by zero.")