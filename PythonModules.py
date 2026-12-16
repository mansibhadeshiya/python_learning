# modules, packages, pip
import requests
# Exercise 1 – Built-in Modules Practice
import math
import random
import datetime
print("Sqrt: ", math.sqrt(144))
print("power: ", math.pow(5,3))
print("Random number: ", random.randint(1,100))
print("Today's date: ", datetime.date.today())
print("Current date & time: ", datetime.datetime.now())

# Exercise 2 – Random OTP Generator
import random
otp_list = []
while len(otp_list) < 3:
    otp = random.randint(100000, 999999)
    if otp not in otp_list:
        otp_list.append(otp)
print("Generated OTPs:", otp_list)

# Exercise 3 – External Package Installation
# check api_test.py
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/1",
        timeout=10
    )
    if response.status_code == 200:
        user = response.json()
        print("Name: ", user["name"])
        print("Email: ", user["email"])
        print("City: ", user["address"]["city"])
    else:
        print("API request failed:", response.status_code)
except requests.exceptions.RequestException as error:
    print("API request failed:", error)

# Day 13 assessment
# Q1. What is a Python module? Give one example. (10 marks)
# Answer: Python module is a python file containing functions, variables. math is a in-build python module example.employee_details.py is also a module which will give employee details.

# Q2. What is the difference between import math and from math import sqrt? (10 marks)
# Answer: "import math" will import whole math module while "from math import sqrt" will only import method "sqrt" from "math" module.

# Q3. Which command installs an external Python package using pip? (10 marks)
# Answer:pip install package_name

# Q4. What is the purpose of __init__.py inside a Python package? (10 marks)
# Amswer: __init__.py is commonly used to mark and initialize a regular Python package.

# Q5. What is the difference between a module and a package? Give an example. (10 marks)
# Answer: A module contains functions, variables. A package organizes related Python modules into a directory.