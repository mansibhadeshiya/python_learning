import sqlite3
from fastapi import FastAPI, HTTPException
import models
from database import get_connection

app = FastAPI()
@app.get("/")
def home():
    return {"message":"Welcome to FastAPI"}
@app.get("/about")
def about():
    return {
        "application":"Employee Management API",
        "version":"1.0"
    }

# python -m uvicorn main:app --reload
# Open Swagger documentation:
# http://127.0.0.1:8000/docs

# Task 2 – Create employee API
def is_email_exists(email):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM employees WHERE email = ?",(email,))
    result = cursor.fetchone()
    connection.close()
    return True if result else False
def is_employee_exists(employee_id):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            "SELECT employee_id FROM employees WHERE employee_id = ?",
            (employee_id,)
        )
        result = cursor.fetchone()
        return result is not None
    finally:
        connection.close()
@app.post("/employees")
def create_employee(employee_json_obj: models.Employee):
    item_dict = employee_json_obj.model_dump()
    connection = get_connection()
    try:
        cursor = connection.cursor()
        if is_email_exists(item_dict["email"]):
            raise HTTPException(status_code=409,detail="Email already exists.")
        cursor.execute("""
            INSERT INTO employees (
                employee_name, email, department,
                experience, monthly_salary
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            item_dict["employee_name"],
            item_dict["email"],
            item_dict["department"],
            item_dict["experience"],
            item_dict["monthly_salary"]
        ))
        connection.commit()
        return item_dict
    except HTTPException:
        connection.rollback()
        raise
    except sqlite3.IntegrityError:
        connection.rollback()
        raise HTTPException(status_code=409,detail="Email already exists.")
    except sqlite3.Error:
        connection.rollback()
        raise HTTPException(status_code=500,detail="Database operation failed.")
    finally:
        connection.close()
# Task 3 – Read employee APIs
@app.get("/employees")
def get_all_employees():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM employees")
    records = cursor.fetchall()
    connection.close()
    if not records:
        return []
    return [models.EmployeeOut(employee_id=record[0], employee_name=record[1], email=record[2],
                               department=record[3],experience=record[4],monthly_salary=record[5]) for record in records]
@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM employees WHERE employee_id = ?",(employee_id,))
    record = cursor.fetchone()
    connection.close()
    if not record:
        raise HTTPException(status_code=404,detail="Employee not found")
    return models.EmployeeOut(employee_id=record[0], employee_name=record[1], email=record[2],
                               department=record[3],experience=record[4],monthly_salary=record[5])
@app.get("/employees/department/{department}")
def get_department_employees(department: str):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM employees WHERE department = ?",(department,))
    records = cursor.fetchall()
    connection.close()
    if not records:
        return []
    return [models.EmployeeOut(employee_id=record[0], employee_name=record[1], email=record[2],
                               department=record[3],experience=record[4],monthly_salary=record[5]) for record in records]
# Task 4 – Update and delete APIs
@app.put("/employees/{employee_id}")
def update_employee(employee_id: int, emp: models.Employee):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        # if not is_employee_exists(employee_id):
        #     connection.close()
        #     raise HTTPException(status_code=404, detail="Employee not found")
        # Build dynamic update query
        fields = []
        values = []
        for key, value in emp.model_dump(exclude_unset=True).items():
            fields.append(f"{key} = ?")
            values.append(value)
        values.append(employee_id)
        cursor.execute(f"UPDATE employees SET {', '.join(fields)} WHERE employee_id = ?", tuple(values))
        connection.commit()
        # Return updated employee
        cursor.execute("SELECT * FROM employees WHERE employee_id = ?", (employee_id,))
        row = cursor.fetchone()
        return models.EmployeeOut(employee_id=row[0], employee_name=row[1], email=row[2], department=row[3],
                                      experience=row[4],monthly_salary=row[5])
    except sqlite3.Error:
        connection.rollback()
        raise HTTPException(status_code=500,detail="Database operation failed")
    finally:
        connection.close()

@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            "DELETE FROM employees WHERE employee_id = ?",
            (employee_id,)
        )
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404,detail="Employee not found")
        connection.commit()
        return {
            "message": "Employee deleted successfully"
        }
    except sqlite3.Error:
        connection.rollback()
        raise HTTPException(status_code=500,detail="Database operation failed")
    finally:
        connection.close()

# Exercise 3 – Employee Salary API
@app.get("/employees/report/salary")
def get_employee_salary_report():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        SELECT 
            COUNT(*),
            COALESCE(SUM(monthly_salary), 0),
            COALESCE(AVG(monthly_salary), 0),
            COALESCE(MAX(monthly_salary), 0),
            COALESCE(MIN(monthly_salary), 0)
        FROM employees
    """)
    result = cursor.fetchone()
    connection.close()
    return {
            "total_employees": result[0],
            "total_monthly_salary": result[1],
            "average_monthly_salary": result[2],
            "highest_monthly_salary": result[3],
            "lowest_monthly_salary": result[4]
        }