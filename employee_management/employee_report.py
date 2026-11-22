import employee_details
import salary_calculator
def display_employee_report():
    emp_dict = employee_details.get_employee_details()
    print(emp_dict)
    annual_salary = salary_calculator.calculate_annual_salary(emp_dict["Monthly Salary"])
    print("Annual Salary: ", annual_salary)
    bonus = salary_calculator.calculate_bonus(emp_dict["Monthly Salary"])
    print("Bonus: ", bonus)
    print("Annual Salary with Bonus: ", annual_salary + bonus)
