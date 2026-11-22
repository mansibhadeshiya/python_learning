# List Comprehensions
# Main challenge – Employee Salary Data Processing System
employees = [
    {"name": "Alex", "department": "IT", "salary": 80000},
    {"name": "Rahul", "department": "HR", "salary": 45000},
    {"name": "Priya", "department": "IT", "salary": 95000},
    {"name": "John", "department": "Finance", "salary": 60000},
    {"name": "Mansi", "department": "IT", "salary": 120000},
    {"name": "Neha", "department": "HR", "salary": 35000}
]
employee_names = [i["name"] for i in employees]
print("Employee Names:", employee_names)
employee_salary = [i["salary"] for i in employees]
print("Employee Salaries: ", employee_salary)
newS = list(filter(lambda x: x["salary"] > 60000, employees))
# print("Employee's salary > 60000: ", newS)
print("Employee's name whose salary > 60000: ",list(map(lambda x: x["name"], newS)))
print("IT Department Employees: ", [i["name"] for i in employees if i["department"].upper() == "IT"])
def give_10_incremented_salary(salary):
    return salary + (salary * 0.1)
print("Salary after 10% Increment: ", [give_10_incremented_salary(i["salary"]) for i in employees])
def get_classification(employee):
    if employee["salary"] >= 100000:
        return "High Salary"
    elif employee["salary"] >= 60000:
        return "Good Salary"
    else:
        return "Average Salary"
classified_list = [get_classification(emp) for emp in employees]
print("Classified list: ", classified_list)
# for i in employees:
#     total_salary += i["salary"]
total_salary = sum(employee_salary)
print("Total Salary: ", total_salary)
if employee_salary:
    print("Average Salary:", sum(employee_salary) / len(employee_salary))
    print("Highest Salary:", max(employee_salary))
    print("Lowest Salary:", min(employee_salary))
else:
    print("No employee salary data available.")

# Exercise 1 – Number List Processing
numbers = [12, 5, 8, 21, 30, 17, 40, 9, 14, 25]
even_numbers = [i for i in numbers if i % 2 == 0]
print("Even numbers: ", even_numbers)
print("Odd numbers: ", [i for i in numbers if i % 2 != 0])
print("Squares: ", [i ** 2 for i in numbers])
print("numbers > 15: ", [i for i in numbers if i > 15])
print("multiplied by 10: ", [i * 10 for i in numbers])
print("Sum of even numbers: ", sum(even_numbers))

# Exercise 2 – Student Marks Analyzer
students = [{"name": "Alex", "marks": 85},{"name": "Rahul", "marks": 45},{"name": "Priya", "marks": 95},{"name": "John", "marks": 65},{"name": "Neha", "marks": 30}]
print("Names: ", [i["name"] for i in students])
marks_list = [i["marks"] for i in students]
print("Marks: ", marks_list)
print("Student's mark >= 75: ", [i["name"] for i in students if i["marks"] >= 75])
print("Failed students: ", [i["name"] for i in students if i["marks"] < 35])
def get_grades(mark):
    if mark >= 90:
        return "A+"
    elif mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 35:
        return "D"
    else:
        return "Fail"
print("Grades: ", [get_grades(i["marks"]) for i in students])
if len(marks_list) > 0:
    print("Average marks: ", sum(marks_list) / len(marks_list))

# Exercise 3 – Product Price Management
products = [    {"name": "Laptop", "price": 55000},    {"name": "Mouse", "price": 500},    {"name": "Keyboard", "price": 1500},    {"name": "Monitor", "price": 12000},    {"name": "Mobile", "price": 25000}]
print("Product's name: ", [i["name"] for i in products])
print("Cost > 10000: ", [i["name"] for i in products if i["price"] > 10000])
def get_disc_price(price):
    return price - (price * 0.1)
print("Price after discount: ", [get_disc_price(i["price"]) for i in products])
print("Cost < 5000: ", [i["name"] for i in products if i["price"] < 5000])
print("Total value: ", sum([i["price"] for i in products]))
print("Price transform with add 10: ", [i["price"] + 10 for i in products])

# Day 12 assesment
Q1. What is the output?
numbers = [1, 2, 3, 4, 5]
result = [x * 2 for x in numbers]
print(result)
Answer: [2, 4, 6, 8, 10]

Q2. What is the difference between a normal for loop and list comprehension?
Answer: numbers = [1,2,3,4,5]
for loop:
new_list = []
for i in numbers:
    new_list.append(i * 2)
list comprehension: [x * 2 for x in numbers]

Q3. What is the output?
numbers = [10, 15, 20, 25, 30]
result = [x for x in numbers if x >= 20]
print(result)
Answer: [20, 25, 30]

Q4. What is the output?
numbers = [1, 2, 3, 4]
result = ["Even" if x % 2 == 0 else "Odd" for x in numbers]
print(result)
Answer: ["Odd", "Even", "Odd", "Even"]

Q5. Explain the difference between map() and filter() with a simple example.
Answer: map() will iterate with each item. filter() will return item if condition true.
Example: numbers = [1, 2, 3, 4]
map_list = list(map(lambda x: x, numbers))
filter_list = list(filter(lambda x: x % 2 == 0, numbers))
