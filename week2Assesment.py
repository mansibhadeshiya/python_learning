# Main practical challenge – Employee Performance and Salary Management System
employees = [
    {
        "name": "Alex",
        "department": "IT",
        "experience": 5,
        "salary": 80000,
        "performance": 85
    },
    {
        "name": "Rahul",
        "department": "HR",
        "experience": 2,
        "salary": 45000,
        "performance": 65
    },
    {
        "name": "Priya",
        "department": "IT",
        "experience": 7,
        "salary": 95000,
        "performance": 95
    },
    {
        "name": "John",
        "department": "Finance",
        "experience": 3,
        "salary": 60000,
        "performance": 72
    },
    {
        "name": "Neha",
        "department": "HR",
        "experience": 1,
        "salary": 35000,
        "performance": 45
    }
]

# Task 1 – Employee data processing (5 marks)
print("Employee Names: ", [emp["name"] for emp in employees])
print("Departments: ", [emp["department"] for emp in employees])
salary_list = [emp["salary"] for emp in employees]
print("Monthly salaries: ", salary_list)
print("Employee count: ", len(employees))

# Task 2 – Employee eligibility (5 marks)
def check_promotion_eligibility(experience, performance):
    return experience >= 3 and performance >= 80
print("Eligible employees: ", [emp["name"] for emp in employees if check_promotion_eligibility(emp["experience"], emp["performance"])])
print("Non-eligible employees: ", [emp["name"] for emp in employees if not check_promotion_eligibility(emp["experience"], emp["performance"])])

# Task 3 – Salary classification (5 marks)
def classify_salary(salary):
    if salary >= 100000:
        return "High Salary"
    elif salary >= 60000:
        return "Good Salary"
    else:
        return "Average Salary"

# Task 4 – Bonus calculation (5 marks)
def calculate_bonus(salary, performance):
    bonus = 0
    if performance >= 90:
        bonus = 20
    elif performance >= 80:
        bonus = 15
    elif performance >= 70:
        bonus = 10
    else:
        bonus = 5
    return salary * bonus / 100

# Task 5 – Statistics (5 marks)
if salary_list:
    total_monthly_salary = sum(salary_list)
    print("Total monthly salary: ", total_monthly_salary)
    print("Average monthly salary: ", total_monthly_salary / len(salary_list))
    print("Highest monthly salary: ", max(salary_list))
    print("Lowest monthly salary: ", min(salary_list))

# Final employee report (10 marks)
for employee in employees:
    print("=" * 35)
    print(f"Employee Name: {employee['name']}")
    print("Department: ", employee["department"])
    print("Experience: ", employee["experience"])
    print(f"Monthly Salary: ₹{employee['salary']:,}")
    print("Performance: ", employee["performance"])
    print(f"Bonus: ₹{calculate_bonus(employee['salary'], employee['performance']):,.2f}")
    print("Promotion eligibility: ", check_promotion_eligibility(employee["experience"], employee["performance"]))
    print("Salary classification: ", classify_salary(employee["salary"]))
    print("=" * 35)
    print("\n")

# Exercise 1 – Student Result Management System
students = [
    {"name": "Amit", "marks": 85},
    {"name": "Riya", "marks": 92},
    {"name": "Karan", "marks": 32},
    {"name": "Neha", "marks": 68},
    {"name": "Jay", "marks": 45}
]
print("Student names: ", [s["name"] for s in students])
print("Passed students: ", [s["name"] for s in students if s["marks"] >= 35])
print("Failed students: ", [s["name"] for s in students if s["marks"] < 35])
def calculate_grade(marks):
   if marks >= 90:
      return "A+"
   elif marks >= 80:
      return "A"
   elif marks >= 70:
      return "B"
   elif marks >= 60:
      return "C"
   elif marks >= 35:
      return "D"
   else:
      return "Fail"
print("Grade list: ", [calculate_grade(s["marks"]) for s in students])
marks_list = [s["marks"] for s in students]
if marks_list:
    print("Average marks: ", sum(marks_list) / len(marks_list))
    print("Highest marks: ", max(marks_list))
    print("Lowest marks: ", min(marks_list))

# Exercise 2 – Number Analysis System
# numbers = list()
# for i in range(0, 10):
#     numbers.append(int(input(f"Enter {i + 1} number: ").strip()))
numbers = [int(input(f"Enter number {i+1}: ")) for i in range(10)]
if len(numbers) > 0:
    print("Even numbers: ", [i for i in numbers if i % 2 == 0])
    print("Odd numbers: ", [i for i in numbers if i % 2 != 0])
    print("Positive numbers: ", [i for i in numbers if i > 0])
    print("Negative numbers: ", [i for i in numbers if i < 0])
    print("Zero numbers:", [i for i in numbers if i == 0])
    print("Numbers greater than 50: ", [i for i in numbers if i > 50])
    print("Sum: ", sum(numbers))
    print("Average: ", sum(numbers) / len(numbers))
    print("Maximum: ", max(numbers))
    print("Minimum: ", min(numbers))
    # print("Numbers divisible by 5: ", [i for i in numbers if i % 5 == 0])
    count_divisible_by_5 = sum(1 for i in numbers if i % 5 == 0)
    print("Count divisible by 5: ", count_divisible_by_5)

# Exercise 3 – Login Authentication System
correct_username = 'python_admin'
correct_password = 'admin_123'
count = 0
while(count < 3):
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()
    if username == correct_username and password == correct_password:
        print("Login Successful")
        break
    elif username != correct_username and password != correct_password:
            print("Invalid Username and Password")
    elif username != correct_username:
        print("Invalid Username")
    else:
        print("Invalid Password")
    count += 1
if count == 3:
    print("Account locked.")

# Final assessment – Week 2 knowledge test
# Q1. Dictionaries
# What is the output?
# employee = {    "name": "Alex",    "salary": 80000,    "department": "IT"}
# employee["salary"] += 5000
# print(employee["salary"])
# Answer: 85000

# Q2. Conditions
# What is the output?
# x = 15
# if x > 20:    
#     print("A")
# elif x > 10:    
#     print("B")
# else:    
#     print("C")
# Answer: B

# Q3. Loops
# What is the output?
# total = 0
# for i in range(1, 5):    
#     total += i
# print(total)
# Answer: 10

# Q4. Functions
# What is the difference between return and print() in Python?
# Answer: return will return the value to the function call. print() will print the value.
# Example: 
# def add(a,b):
#     return a+b
# result = add(1,2)
# print("result: ", result)

# Q5. List comprehensions
# What is the output?
# numbers = [1, 2, 3, 4, 5, 6]
# result = [x * 2 for x in numbers if x % 2 == 0]
# print(result)
# Answer: [4, 8, 12]
