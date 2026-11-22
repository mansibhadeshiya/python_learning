# string operations
print("===== EMPLOYEE PROFILE =====")

# Main challenge
emp_name = input("Employee Name:")
emp_ID = input("Employee ID:")
department = input("Department:").strip().upper()
city = input("City:")
email = input("Email:").strip().lower()
print(f"Employee Name: {emp_name.strip().title()}")
if emp_name:
    print(f"First Name: {emp_name.split()[0]}")
else:
    print("First Name: Not provided")
print(f"Employee ID: {emp_ID}")
print(f"Department: {department}")
print(f"City: {city}")
print(f"Email: {email}")
print(f"Name Length: {len(emp_name)}")

print("===== PROFILE GENERATED SUCCESSFULLY =====")
print("\n")

# Exercise 1 – String Analyzer
input_str = input("Input:")
print(f"Input: {input_str}")
print(f"Uppercase: {input_str.upper()}")
print(f"Lowercase: {input_str.lower()}")
print(f"Characters: {len(input_str)}")
print(f"Words: {len(input_str.split())}")
print(f"Reversed: {input_str[::-1]}")
print("\n")

# Exercise 2 – Email Validator
email = input("Enter email: ").strip().lower()
contains_at = "@" in email
ends_with_com = email.endswith(".com")
print("Contains @:", contains_at)
print("Ends with .com:", ends_with_com)
print("Email Valid:", contains_at and ends_with_com)
print("\n")

# Exercise 3 – Username Generator
first_name = input("First Name: ").strip().lower()
last_name = input("Last Name: ").strip().lower()
birth_year = input("Birth Year: ").strip()
print(f"Generated Username: {first_name}_{last_name}{birth_year}")

# Day 4 assessment
# Q1. What is the output?
# name = "Python"
# print(name[2])
# Answer: t

# Q2. What is the output?
# text = "Developer"
# print(text[0:4])
# Answer: Deve

# Q3. What is the difference between upper() and lower()?
# Answer: upper() converts string to upper case & lower() converts string into lower case.

# Q4. What is the difference between strip() and replace()?
# Answer: strip() will remove extra spaces in string & replace() will replace given string with new string. Ex. apple.replace("p","o").

# Q5. What is the output?
# name = "Alex"
# age = 25
# print(f"My name is {name} and I am {age} years old.")
# Answer: My name is Alex and I am 25 years old.