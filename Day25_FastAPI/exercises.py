import sqlite3
from fastapi import FastAPI, HTTPException
from database import get_student_connection,get_product_connection
import models

app = FastAPI()

# Exercise 1 – Student Management API
@app.post("/students")
def add_student(json_obj:models.Student):
    item_dict = json_obj.model_dump(exclude_unset=True)
    connection = get_student_connection()
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT email FROM students WHERE email = ?",(item_dict["email"],))
        result = cursor.fetchone()
        if result:
            connection.close()
            raise HTTPException(status_code=409, detail="Student with same email already exists.")
        cursor.execute("""
            INSERT INTO students VALUES (?,?,?,?)
        """,(item_dict["student_id"],item_dict["student_name"],
                item_dict["email"],item_dict["marks"]))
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
@app.get("/students")
def get_all_students():
    connection = get_student_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()
    connection.close()
    if not records:
        return []
    return [models.Student(student_id=record[0], student_name=record[1], email=record[2],
                                  marks=record[3]) for record in records]
@app.get("/students/{student_id}")
def get_student(student_id: int):
    connection = get_student_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM students WHERE student_id = ?",(student_id,))
    record = cursor.fetchone()
    connection.close()
    if not record:
        raise HTTPException(status_code=404,detail="Student not found")
    return models.Student(student_id=record[0], student_name=record[1], email=record[2], marks=record[3])

# Exercise 2 – Product Management API
@app.post("/products")
def add_product(json_obj:models.Product):
    item_dict = json_obj.model_dump(exclude_unset=True)
    connection = get_product_connection()
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT product_id FROM products WHERE product_id = ?",(item_dict["product_id"],))
        result = cursor.fetchone()
        if result:
            connection.close()
            raise HTTPException(status_code=409, detail="Product already exists.")
        cursor.execute("""
            INSERT INTO products VALUES (?,?,?,?,?)
        """,(item_dict["product_id"],item_dict["product_name"],
                item_dict["category"],item_dict["price"],item_dict["quantity"]))
        connection.commit()
        return item_dict
    except HTTPException:
        connection.rollback()
        raise
    except sqlite3.IntegrityError:
        connection.rollback()
        raise HTTPException(status_code=409,detail="Product ID already exists.")
    except sqlite3.Error:
        connection.rollback()
        raise HTTPException(status_code=500,detail="Database operation failed.")
    finally:
        connection.close()
@app.get("/products")
def get_all_products():
    connection = get_product_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM products")
    records = cursor.fetchall()
    connection.close()
    if not records:
        return []
    return [models.Product(product_id=record[0],product_name=record[1],
                           category=record[2],price=record[3],
                           quantity=record[4]) for record in records]
@app.put("/products/{product_id}")
def update_product(product_id: int,update_product:models.ProductUpdate):
    connection = get_product_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT product_id FROM products WHERE product_id = ?",(product_id,))
    result = cursor.fetchone()
    if not result:
        connection.close()
        raise HTTPException(status_code=404, detail="Product not found")
    cursor.execute("UPDATE products SET price = ?, quantity = ? WHERE product_id = ?",
                   (update_product.price,update_product.quantity,product_id))
    connection.commit()
    cursor.execute("SELECT * FROM products WHERE product_id = ?",(product_id,))
    record = cursor.fetchone()
    connection.close()
    return models.Product(product_id=record[0],product_name=record[1],
                           category=record[2],price=record[3],
                           quantity=record[4])
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    connection = get_product_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT product_id FROM products WHERE product_id = ?",(product_id,))
    result = cursor.fetchone()
    if not result:
        connection.close()
        raise HTTPException(status_code=404, detail="Product not found.")
    cursor.execute("DELETE FROM products WHERE product_id = ?",(product_id,))
    connection.commit()
    connection.close()
    return {"message":"Product deleted successfully."}
@app.get("/product_price/{amount}")
def get_product_more_than_price(amount:int):
    if amount < 0:
        raise HTTPException(status_code=400,detail="Amount must be greater than 0")
    connection = get_product_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM products WHERE price > ?",(amount,))
    records = cursor.fetchall()
    connection.close()
    if not records:
        return []
    return [models.Product(product_id=record[0],product_name=record[1],
                           category=record[2],price=record[3],
                           quantity=record[4]) for record in records]

# Knowledge assessment
# 1. What is an API? Explain how a React Native app communicates with a FastAPI backend.
# Ans: API is Application Programming Interface. It allows two applications to communicate with each other.
# Example: Your React Native app sends an HTTP request to a Python backend. The backend processes the request and returns JSON data.
# Mobile App sends HTTP request -> REST API(JSON) -> FastAPI Backend processes requests -> SQLite Database stores employee records.

# 2. Explain the difference between GET, POST, PUT, and DELETE with practical examples.
# Ans: Method:Purpose:Example
# GET:Retrieve data:Get all employees
# POST:Create data:Add employee
# PUT:Update data:Update employee
# DELETE:Delete data:Remove employee
# Ex: @app.get("/emploees")
# def get_all_employees():
#     pass
# @app.post("/employees")
# def create_employee(employee_json_obj: models.Employee):
#     pass
# @app.put("/employees/{employee_id}")
# def update_employee(employee_id: int, emp: models.Employee):
#     pass
# @app.delete("/employees/{employee_id}")
# def delete_employee(employee_id: int):
#     pass

# 3. What is FastAPI? Explain its advantages over writing a basic Python HTTP server.
# Ans: FastAPI is a modern Python framework for building APIs.
# Benefits:
# - Fast and lightweight.
# - Automatic API documentation.
# - Built-in request validation with Pydantic.
# - Supports asynchronous programming.
# - Easy integration with SQLite and other databases.

# 4. What is Pydantic? How does FastAPI validate incoming JSON data?
# Ans: Pydantic validates incoming data. 
# Ex: from pydantic import BaseModel
# class Employee(BaseModel):
#     employee_name: str
#     department: str
#     experience: int
#     monthly_salary: float
# If someone sends a string instead of a valid number for experience, FastAPI/Pydantic validates the request and returns a validation error when it cannot convert the value.
    
# 5. What is the difference between HTTP status codes 200, 201, 400, 404, and 422? Give examples.
# Ans: Code:Meaning
# 200:Successful request
# 201:Resource created
# 204:Successful, no response body
# 400:Bad request
# 404:Resource not found
# 422:Request validation failed
# 500:Internal server error