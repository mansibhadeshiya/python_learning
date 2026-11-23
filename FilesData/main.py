# Main challenge – Employee Record Management System
# Task 1 – Add employee records
def add_employee():
    with open("employee.txt","a") as file:
        emp_name = input("Enter employee name: ").strip()
        emp_id = input("Enter employee id: ").strip()
        department = input("Enter department: ").strip()
        monthly_salary = int(input("Enter monthly salary: ").strip())
        experience = int(input("Enter experience: ").strip())
        file.write(f"{emp_name},{emp_id},{department},{monthly_salary},{experience}\n")
add_employee()

# Task 2 – Display employee records
def display_employees():
    with open("employee.txt","r") as file:
        content = file.read()
        print("employee records: ", content)
display_employees()

# Task 3 – Append employee records
with open("employee.txt", "a") as file:
    print("Add another employee")
    emp_name = input("Enter employee name: ").strip()
    emp_id = input("Enter employee id: ").strip()
    department = input("Enter department: ").strip()
    monthly_salary = int(input("Enter monthly salary: ").strip())
    experience = int(input("Enter experience: ").strip())
    file.write(f"{emp_name},{emp_id},{department},{monthly_salary},{experience}\n")

# Task 4 – Search employee by ID
def search_employee():
    emp_id = input("Enter employee id: ").strip()
    if(len(emp_id) > 0):
        found = False
        with open("employee.txt", "r") as file:
            for emp_detail in file:
                employee = emp_detail.strip().split(",")
                if employee[1] == emp_id:
                    print("Employee Details:", employee)
                    found = True
                    break
        if not found:
            print("Employee not found")
    else:
        print("Invalid employee id")
search_employee()

# Task 5 – Employee statistics
def employee_statistics():
    with open("employee.txt","r") as file:
        content = file.readlines()
        print(content)
        salary_list = [int(i.split(",")[-2]) for i in content]
        print(salary_list)
        if len(salary_list) > 0:
            print("Total number of employees: ", len(salary_list))
            print("Total monthly salary: ", sum(salary_list))
            print("Average monthly salary: ", sum(salary_list) / len(salary_list))
            print("Highest monthly salary: ", max(salary_list))
            print("Lowest monthly salary: ", min(salary_list))
employee_statistics()


