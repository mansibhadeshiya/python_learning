# Tuple operations
# 3. Main challenge – Employee Information Management System

# employee = ('ABC', 101, 'IT', 'Ahmedabad', 50000)
# print("Employee Details: ", employee)
# print("Employee Name: ", employee[0])
# print("Employee Salary: ", employee[-1])
# print("First Three Details: ", employee[:3])
# emp_name, emp_ID, department, city, salary = employee
# print("Employee Name: ", emp_name)
# print("Employee ID: ", emp_ID)
# print("Department: ", department)
# print("City: ", city)
# print("Salary: ", salary)
# print("Total Elements: ", len(employee))
# print("Department Exists: ", department in employee)
# employee_list = list(employee)
# employee_list[3] ='Pune'
# employee = tuple(employee_list)
# print("Updated Employee Details: ", employee)
# print("\n")

# Exercise 1 – Student Information System
# student = ("Rahul", 25, "Computer Engineering", 85, "Ahmedabad")
# print(f"Student Details: {student}")
# name, age, course, marks, city = student
# print(f"Name: {name}")
# print(f"Age: {age}")
# print(f"Course: {course}")
# print(f"Marks: {marks}")
# print(f"City: {city}")
# print(f"Total Details: {len(student)}")

# Exercise 2 – Tuple Operations
# numbers = (10, 20, 30, 40, 20, 50, 20, 60)
# print("Original Tuple: ", numbers)
# print("Occurences of 20: ", numbers.count(20))
# print("index of 40: ", numbers.index(40))
# print("First four elements: ", numbers[:4])
# print("Last three elements: ", numbers[-3:])
# print("Reverse Tuple: ", numbers[::-1])
# print("Is 50 exists in tuple: ", 50 in numbers)

# Exercise 3 – Tuple to List Conversion
languages = ("Python", "Java", "JavaScript", "C++")
print("Original Tuple: ", languages)
languages_list = list(languages)
languages_list.append("TypeScript")
if "Java" in languages_list:
    languages_list.remove("Java")
if "C++" in languages_list:
    languages_list[languages_list.index("C++")] = "C#"
languages = tuple(languages_list)
print("Updated Tuple: ", languages)

# Day 6 assessment
# Q1. What is the output?
# languages = ("Python", "Java", "JavaScript")
# print(languages[1])
# Answer: Java

# Q2. What is the main difference between a list and a tuple?
# Answer: list syntex is [] and it is mutable. Tuple syntex is () and it is unmutable.

# Q3. What is the output?
# numbers = (10, 20, 30, 20, 40)
# print(numbers.count(20))
# Answer: 2

# Q4. What happens when you execute this code?
# employee = ("Alex", 101, "IT")
# employee[1] = 102
# Answer: Error because Tuple is unmutable.

# Q5. What is the output?
# employee = ("Alex", 101, "IT")
# name, employee_id, department = employee
# print(name)
# print(employee_id)
# print(department)
# Answer: 
# Alex
# 101
# IT