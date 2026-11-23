# Exercise 1 – Personal Diary Application
from datetime import datetime
current_date = datetime.now()
with open("diary.txt","a") as file:
    data = input("Your dairy entry: ").strip()
    file.write(f"{current_date}: {data}\n")
with open("diary.txt","r") as file:
    print(file.read())

# # Exercise 2 – Word Counter Application
with open("sample.txt","r") as file:
    content = file.read()
    print("Total characters: ", len(content))
    words = content.split()
    print("Total words: ", len(words))
    lines = content.splitlines()
    print("Total lines:", len(lines))
    print("count of python: ", content.count("Python"))

# Exercise 3 – Student Marks File Management
students = []
for i in range(5):
    name = input("Enter student name: ").strip()
    while True:
        try:
            marks = int(input("Enter marks: ").strip())
            if 0 <= marks <= 100:
                break
            print("Invalid marks. Marks must be between 0 and 100.")
        except ValueError:
            print("Enter valid number in marks")
    students.append((name, marks))
with open("students.txt","a") as file:
    for name, marks in students:
        file.write(f"{name},{marks}\n")
with open("students.txt", "r") as file:
    records = file.readlines()
    student_data = [
        (line.strip().split(",")[0], int(line.strip().split(",")[1]))
        for line in records
    ]
    if student_data:
        marks_list = [marks for name, marks in student_data]
        print("Students:", student_data)
        print("Average marks:", sum(marks_list) / len(marks_list))
        print(
            "Students scoring 75 or above:",
            [(name, marks) for name, marks in student_data if marks >= 75]
        )
        print("Highest marks:", max(marks_list))

# Day 15 assessment
# Q1. What is the difference between w mode and a mode in Python file handling?
# Answer: w mode will create & overwrite data. a mode will append the data at the end.

# Q2. What is the difference between read(), readline(), and readlines()?
# Answer: read() will return all content in string format. readline() will return a single line. readlines() will return all data in list of strings format.

# Q3. What is the purpose of with open() in Python?
# Answer: with open() is used for file operations & it will close file after code executed. we don't have to do file.close() 

# Q4. What will be the output of the following code?
# with open("test.txt", "w") as file:
#     file.write("Python\n")
#     file.write("Java\n")
# with open("test.txt", "a") as file:
#     file.write("JavaScript\n")
# with open("test.txt", "r") as file:
#     print(file.read())
# Answer:
# Python
# Java
# JavaScript

# Q5. Write a Python program to create a file named hello.txt, write "Welcome to Python" into it, and then read and display the content.
# Answer:
# with open("hello.txt","w") as file:
#     file.write("Welcome to Python")
# with open("hello.txt","r") as file:
#     print(file.read())