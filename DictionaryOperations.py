# Dictionary operations
# Main challenge – Employee Database Management System
employee = {
    "name": "Alex",
    "employee_id": 101,
    "department": "IT",
    "city": "Ahmedabad",
    "salary": 50000,
    "experience": 5
}
print("Employee: ", employee)
print("Employee Name: ", employee["name"])
print("Employee ID: ", employee.get("employee_id",0))
print("Department: ", employee.get("department"))
employee["email"] = "abc@gmail.com"
employee["salary"] = 60000
employee["city"] = "Pune"
employee["skills"] = ["Python", "Java", "SQL"]
print("Keys: ", employee.keys())
print("Values: ", employee.values())
for key, value in employee.items():
    print(f"{key}: {value}")
print("is email exists: ", "email" in employee.keys())
print("Total elements count: ", len(employee.keys()))
employee.pop("experience")
print("Updated employee: ", employee)

# Exercise 1 – Student Marks Management
student = {
    "name": "Rahul",
    "maths": 85,
    "science": 90,
    "english": 78,
    "computer": 95
}
print("Student: ", student)
print("Name: ", student["name"])
totalMarks = 0
count = 0
marksSet = list()
for key, value in student.items():
    if(key != "name"):
        totalMarks += value
        count += 1
        marksSet.append(value)
        print(f"{key}: {value}")
print("total marks: ", totalMarks)
print("Average marks: ", totalMarks / count)
print("Highest marks: ", max(marksSet))
print("Lowest marks: ", min(marksSet))
print("Total subjects: ", count)

# Exercise 2 – Product Inventory Management
product = {
    "product_id": 1001,
    "product_name": "Laptop",
    "price": 55000,
    "quantity": 10
}
print("Product: ", product)
product["price"] = 60000
product["quantity"] = 15
product["category"] = "Electronics"
print("Total inventory value: ", product.get("price", 0) * product.get("quantity", 0))
print("Is category exists: ", "category" in product.keys())
product.pop("product_id")
print("Updated dictionary: ", product)

# Exercise 3 – Nested Employee Database
employees = {
    "emp_101": {
        "name": "Alex",
        "department": "IT",
        "salary": 50000
    },
    "emp_102": {
        "name": "Rahul",
        "department": "HR",
        "salary": 45000
    },
    "emp_103": {
        "name": "Priya",
        "department": "Finance",
        "salary": 55000
    }
}
print(employees)
print(employees["emp_101"]["department"])
print(employees["emp_102"]["salary"])
employees["emp_103"]["salary"] = 60000
employees["emp_104"] = {"name":"John","department":"IT", "salary": 48000}
TotalSalary = 0
for details in employees.values():
    TotalSalary += details['salary']
    print(f"Name: {details['name']} & Salary: {details['salary']}")
print("Total Employee Salary:", TotalSalary)
print(employees)

# Day 8 assessment
# Q1. What is the output?
# employee = {    "name": "Alex",    "salary": 50000,    "department": "IT"}
# print(employee["name"])
# Answer: Alex

# Q2. What is the difference between get() and square-bracket access (dictionary[key])?
# Answer: get() is a safe way to get a value and you can give default value in get(). square-bracket access (dictionary[key]) will give error if key is not exists in dictionary.

# Q3. What is the output?
# student = {    "name": "Rahul",    "marks": 85}
# student["marks"] = 95
# student["city"] = "Ahmedabad"
# print(student)
# Answer: {"name": "Rahul", "marks": 95, "city": "Ahmedabad"}

# Q4. What is the difference between keys(), values() and items()?
# keys() will give all keys of dictionary.
# values() will give all values of dictionary.
# items() will give you key, value pair of dictionary.

# Q5. What is the output?
# employees = {    "emp_101": {        "name": "Alex",        "salary": 50000    },    "emp_102": {        "name": "Rahul",        "salary": 45000    }}
# print(employees["emp_102"]["name"])
# print(employees["emp_101"]["salary"])
# Answer: 
# Rahul
# 50000
