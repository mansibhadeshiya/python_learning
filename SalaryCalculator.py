# Employee salary calculator
print("===== EMPLOYEE SALARY CALCULATOR =====")
empName = input("Enter employee name: ")
empID = input("Enter employee ID: ")
empDep = input("Enter department: ")
empMonthlySalary = input("Enter monthly salary: ")

monthSalary = int(empMonthlySalary)
annualSalary = int(monthSalary * 12)

print("===== EMPLOYEE DETAILS =====")
print("Name: ", empName)
print("Employee ID: ", empID)
print("Department: ", empDep)
print("Monthly Salary: ", monthSalary)
print("Annual Salary: ", annualSalary)

print("===== DATA TYPES =====")
print("Name: ", type(empName))
print("Employee ID: ", type(empID))
print("Department: ", type(empDep))
print("Monthly Salary: ", type(monthSalary))
print("Annual Salary: ", type(annualSalary))
print("======================================")


print("===== PERSONAL INFORMATION =====")
Name = input("Name: ")
Age = input("Age: ")
City = input("City: ")
Profession = input("Profession: ")
Experience = input("Experience: ")
print("Name: ", Name)
print("Age: ", Age)
print("City: ", City)
print("Profession: ", Profession)
print("Experience: ", Experience)
print("Name: ", type(Name))
print("Age: ", type(Age))
print("City: ", type(City))
print("Profession: ", type(Profession))
print("Experience: ", type(Experience))
print("================================")


print("==== Salary convertor ====")
monthlySalary = input("Enter monthly salary: ")
monthlySalary = int(monthlySalary)
annualSalary = monthlySalary * 12
increMonth = monthlySalary + monthlySalary * 0.1
increAnnual = increMonth * 12
print("Monthly Salary:", monthlySalary)
print("Annual Salary:", annualSalary)
print("Salary After 10% Increment:", increMonth)
print("Annual Salary After Increment:", increAnnual)
