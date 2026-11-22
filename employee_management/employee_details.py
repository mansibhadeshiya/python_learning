def get_employee_details():
    employee_name = input("Employee Name: ").strip()
    employee_ID = input("Employee ID: ").strip()
    department = input("Department: ").strip()
    monthly_salary = int(input("Monthly Salary: ").strip())
    return {
        "Employee Name": employee_name,
        "Employee ID": employee_ID,
        "Department": department,
        "Monthly Salary": monthly_salary
    }
