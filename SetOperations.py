# SetOperations

# 3. Main challenge – Employee Skills Management System
employee_1 = {"Python", "Java", "React Native", "SQL"}
employee_2 = {"Python", "Node.js", "React Native", "AWS"}
print(employee_1)
print(employee_2)
employee_1.add("Docker")
employee_2.add("TypeScript")
employee_1.discard("Java")
print("Updated employee_1: ", employee_1)
print("Updated employee_2: ", employee_2)
all_employee = employee_1 | employee_2
print("Union: ", all_employee)
print("Intersection: ", employee_1 & employee_2)
print("only employee 1 has: ", employee_1 - employee_2)
print("only employee 2 has: ", employee_2 - employee_1)
print("Symmetric Difference: ", employee_1 ^ employee_2)
print("Total unique skills count: ", len(all_employee))

# Exercise 1 – Remove Duplicates from a List
numbers = [10, 20, 30, 20, 40, 10, 50, 30, 60]
print("Numbers: ", numbers)
numbers_set = set(numbers)
print("Numbers set: ", numbers_set)
print("Count: ", len(numbers_set))
numbers = list(numbers_set)

# Exercise 2 – Student Course Management
student_1 = {"Python", "Java", "SQL"}
student_2 = {"Python", "React Native", "SQL"}
student_3 = {"Python", "AWS", "Docker"}
print("All courses: ", student_1 | student_2 | student_3)
print("Common between student 1 & student 2: ", student_1 & student_2)
print("Common among all: ", student_1 & student_2 & student_3)
print("Course taken by student 1 but not student 2: ", student_1 - student_2)
print("Course taken by student 2 or student 3 but not both: ", student_2 ^ student_3)

# Exercise 3 – Unique User Registration
usernames = {"mansi", "rahul", "alex", "john"}
print("Usernames: ", usernames)
usernames.add("priya")
usernames.add("mansi")
print("Usernames: ", usernames)
print("Is mansi exists: ", "mansi" in usernames)
if "john" in usernames:
    usernames.remove("john")
print("Updated usernames: ", usernames)
print("total count: ", len(usernames))
new_username = input("Enter username: ").strip().lower()
if new_username and new_username not in usernames:
    usernames.add(new_username)
    print("Username registered successfully")
else:
    print("Username is empty or already exists")
print("Updated usernames: ", usernames)

# Day 7 assessment
# Q1. What is the output?
# numbers = {10, 20, 30, 20, 40, 10}
# print(len(numbers))
# Answer: 4

# Q2. What is the difference between a list and a set?
# Answer: list can have duplicate values but set has only unique values.

# Q3. What is the output?
# a = {1, 2, 3, 4}
# b = {3, 4, 5, 6}
# print(a & b)
# Answer: {3, 4}

# Q4. What is the difference between remove() and discard() in sets?
# Answer: remove() will return an error if element is not in a set but discard() will do nothing if element is not in a set.

# Q5. What is the output?
# a = {"Python", "Java"}
# b = {"Python", "Node.js"}
# print(a | b)
# print(a - b)
# print(a ^ b)
# Answer: 
# {"Python", "Java", "Node.js"}
# {"Java"}
# {"Java", "Node.js"}