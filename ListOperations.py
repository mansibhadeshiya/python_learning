# List operations
#  Main challenge – Employee Management System

employees = ["A", "G", "C", "L", "E"]
print("Employees: ", employees)
employees.append("F")
print("Employees after append: ", employees)
employees.insert(2, 'NewE')
print("Employees after insert: ", employees)
if 'E' in employees:
    employees.remove('E')
print("Employees after remove: ", employees)
print("First employee: ", employees[0])
print("Last employee: ", employees[-1])
print("First 3 employees: ", employees[:3])
employees.sort()
print("Employees after sort: ", employees)
employees = employees[::-1]
print("Employees after reverse: ", employees)
print("Employees len: ", len(employees))
print("\n")

# Exercise 1 – Student Marks Analyzer
marks = [78, 85, 92, 65, 88, 95, 72]
print("Marks list: ", marks)
print("Total Marks: ", sum(marks))
if len(marks) > 0 :
    print("Average Marks: ", sum(marks) / len(marks))
    print("Highest Marks: ", max(marks))
    print("Lowest Marks: ", min(marks))
else:
    print("list is empty")
print("Total Students: ", len(marks))
print("\n")

# Exercise 2 – Shopping Cart
cart = ["Laptop", "Mouse", "Keyboard"]
print("Initial Cart: ", cart)
cart.append("Monitor")
cart.insert(1, "Headphones")
if 'Mouse' in cart:
    cart.remove("Mouse")
print("Fianl Cart: ", cart)
print("Total Products: ", len(cart))
print("\n")

# Exercise 3 – Number List Operations
numbers = [45, 12, 78, 34, 12, 90, 56]
print("Original List: ", numbers)
print("Occurance: ", numbers.count(12))
print("Index of 78: ", numbers.index(78))
numbers.sort()
print("Ascending: ", numbers)
numbers.sort(reverse=True)
print("Descending: ", numbers)
print("First 3 numbers: ", numbers[:3])
print("\n")

# 5. Day 5 assessment
# Q1. What is the output?
# numbers = [10, 20, 30, 40]
# print(numbers[2])
# Answer: 30

# Q2. What is the difference between append() and insert()?
# Answer: append() will add item at the end of the list and insert() will add item at specific index in list.

# Q3. What is the output?
# fruits = ["Apple", "Banana", "Mango"]
# fruits.append("Orange")
# print(len(fruits))
# Answer: 4

# Q4. What is the difference between remove() and pop()?
# Answer: remove() will delete given item from the list and pop() will remove and return the given index or last index from the list.

# Q5. What is the output?
# numbers = [5, 2, 8, 1, 9]
# numbers.sort()
# print(numbers)
# Answer: [1, 2, 5, 8, 9]