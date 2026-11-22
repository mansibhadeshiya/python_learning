# Loop Statements
# Main challenge – Employee Attendance Management System
total_employees_count = int(input("Enter total employees: ").strip())
present_count = 0
absent_count = 0
for i in range(total_employees_count):
   employee_name = input(f"Employee {i+1} Name: ").strip()
   while True:
    employee_att = input("Attendance (P/A): ").strip().upper()
    if employee_att == "P" or employee_att == "A":
        break
    print("Invalid input. Please enter P or A.")
   if employee_att == "P":
      present_count += 1
   elif employee_att == "A":
      absent_count += 1
print("Total Employees: ", total_employees_count)
print("Present: ", present_count)
print("Absent: ", absent_count)
if total_employees_count <= 0:
    print("Please enter at least one employee.")
else:
    perc = (present_count / total_employees_count) * 100
    print(f"Attendance percentage: {perc}%")
    if perc >= 75:
        print("Good Attendance")
    else:
        print("Low Attendance")

# Exercise 1 – Multiplication Table
number = int(input("Enter number: ").strip())
for i in range(1,11):
    print(f"{number} x {i} = {number*i}")

# Exercise 2 – Number Analyzer
user_number = int(input("Enter number: ").strip())
total_sum = 0
even_count = 0
odd_count = 0
even_sum = 0
odd_sum = 0
for i in range(1, (user_number+1)):
    total_sum += i
    if i % 2 == 0:
        even_count += 1
        even_sum += i
    else:
        odd_count += 1
        odd_sum += i
print("Total sum: ", total_sum)
print("Even numbers: ", even_count)
print("Odd numbers: ", odd_count)
print("Even sum: ", even_sum)
print("Odd sum: ", odd_sum)

# Exercise 3 – Password Retry System
correct_pass = 'python123'
count = 0
while count < 3:
    password = input("Enter password: ").strip()
    if password == correct_pass:
        print("Login Successful.")
        break
    else:
        print("Invalid Password")
        count += 1
if count == 3:
    print("Account Locked.")

# Day 10 assessment
# Q1. What is the output?
# for i in range(1, 6):    
#     print(i)
# Answer: 1 2 3 4 5

# Q2. What is the difference between for and while loops?
# Answer: for loop will execute the code untill the range complete. while loop will execute the code when condition remains true.

# Q3. What is the output?
# for i in range(1, 6):    
#     if i == 3:        
#         continue    
#     print(i)
# Answer: 1 2 4 5

# Q4. What is the output?
# total = 0
# for i in range(1, 5):    
#     total += i
#     print(total)
# Answer: 10

# Q5. How many times will Hello be printed?
# for i in range(1, 4):
#     for j in range(1, 3):   
#         print("Hello")
# Answer: 6
