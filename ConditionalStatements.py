# Conditional statements

# Main challenge – Employee Eligibility and Salary Classification System
employee_name = input("Employee name: ").strip()
employee_age = int(input("Employee age: ").strip())
experience = int(input("Experience: ").strip())
monthly_salary = int(input("Monthly salary: ").strip())
department = input("Department: ").strip().upper()
print("\n")
age_condition = employee_age >= 21
exp_condition = experience >= 2
print("Is employee 21 years old: ", age_condition)
print("Is experience at least 2 years: ", exp_condition)
if age_condition and exp_condition:
    print("Eligible for Job")
elif not age_condition:
    print("Age required at least 21 years")
elif not exp_condition:
    print("Required minimum 2 years experience")
if monthly_salary >= 100000:
    print("High Salary")
elif monthly_salary >= 60000 and monthly_salary <= 99999:
    print("Good Salary")
elif monthly_salary >= 30000 and monthly_salary <= 59999:
    print("Average Salary")
elif monthly_salary <30000:
    print("Entry-Level Salary")
department_condition = department in ("IT", "ENGINEERING")
print("Is employee from technical department: ", department_condition)
print("Is employee eligible for senior: ", experience >= 5 and employee_age >= 25)

# Exercise 1 – Student Grade Calculator
student_name = input("Student name: ").strip()
student_marks = int(input("Marks: ").strip())
if student_marks < 0 or student_marks > 100:
    print("Invalid Marks")
elif student_marks >= 90:
    print("Grade A+")
elif student_marks >= 80:
    print("Grade A")
elif student_marks >= 70:
    print("Grade B")
elif student_marks >= 60:
    print("Grade C")
elif student_marks >= 35:
    print("Grade D")
else:
    print("Fail")
if 75 <= student_marks <= 100:
    print("Distinction")

# Exercise 2 – Login Authentication System
correct_username = "admin"
correct_password = "python123"
username = input("Enter username: ").strip()
password = input("Enter password: ").strip()
if username == correct_username and password == correct_password:
    print("Login Successful")
elif username != correct_username and password != correct_password:
    print("Invalid Username and Password")
elif username != correct_username:
    print("Invalid Username")
else:
    print("Invalid Password")

# Exercise 3 – Electricity Bill Calculator
electricity_units = int(input("Electricity units consumed from the user: ").strip())
if electricity_units >= 0:
    print("Electricity units is valid")
    total_bill = 0
    if electricity_units <= 100:
        total_bill = 2 * electricity_units
    elif electricity_units >= 101 and electricity_units <= 200:
        first_bill = 2 * 100
        second_bill = 3 * (electricity_units - 100)
        total_bill = first_bill + second_bill
    elif electricity_units >= 201 and electricity_units <= 300:
        first_bill = 2 * 100
        second_bill = 3 * 100
        third_bill = 5 * (electricity_units - 200)
        total_bill = first_bill + second_bill + third_bill
    elif electricity_units > 300:
        first_bill = 2 * 100
        second_bill = 3 * 100
        third_bill = 5 * 100
        fourth_bill = 7 * (electricity_units - 300)
        total_bill = first_bill + second_bill + third_bill + fourth_bill
    print("Consumed Units: ", electricity_units)
    print("Total Bill: ", total_bill)
    if total_bill > 1000:
        surcharge = total_bill * 0.05
        total_bill += surcharge
        print("Total bill after 5% surcharge:", total_bill)
else:
    print("Electricity units is not valid")

# Day 9 assessment
# Q1. What is the output?
# age = 25
# if age >= 18:    
#     print("Adult")
# else:    
#     print("Minor")
# Answer: Adult

# Q2. What is the difference between if, elif, and else?
# if will execute code if condition is true. elif will be used for multiple if conditions. else will execute if above conditions are not true.

# Q3. What is the output?
# marks = 85
# if marks >= 90:    
#     print("Grade A")
# elif marks >= 75:    
#     print("Grade B")
# else:    
#     print("Grade C")
# Answer: Grade B

# Q4. What is the difference between and and or operators in conditional statements?
# Answer: and will return true only if all conditions are ture. or will return true if any one condition is true.

# Q5. What is the output?
# age = 25
# experience = 4
# if age >= 21 and experience >= 3:    
#     print("Eligible")
# else:    
#     print("Not Eligible")
# Answer: Eligible
