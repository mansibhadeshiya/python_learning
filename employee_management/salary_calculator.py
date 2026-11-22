def calculate_annual_salary(monthly_salary):
    return monthly_salary * 12

def calculate_bonus(monthly_salary):
    current_bonus_per = 0
    if monthly_salary >= 100000:
        current_bonus_per = 20
    elif monthly_salary >= 60000:
        current_bonus_per = 15
    elif monthly_salary >= 30000:
        current_bonus_per = 10
    elif monthly_salary < 30000:
        current_bonus_per = 5
    return monthly_salary * current_bonus_per / 100
