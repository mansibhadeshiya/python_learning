import sqlite3
from fastapi import FastAPI,Depends,HTTPException
from database import get_db
from models import ExpenseCreate,ExpenseUpdate,ExpenseOut, ResponseExpense, Category
# Main practical challenge – Personal Expense Tracker API
app = FastAPI()
# Task 3 – Create and retrieve expenses
@app.post("/expenses",response_model=ResponseExpense)
def create_expense(obj: ExpenseCreate,db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("""
            INSERT INTO expenses (
                title,amount,category,description,expense_date
            ) VALUES (?,?,?,?,?)
        """,(obj.title,obj.amount,obj.category,obj.description,obj.expense_date))
        db.commit()
        new_id = cursor.lastrowid
        return ResponseExpense(message="Expense created successfully",
                               expense_id=new_id,
                               title=obj.title,
                               amount=obj.amount,
                               category=obj.category,
                               description=obj.description,
                               expense_date=obj.expense_date)
    except HTTPException:
        db.rollback()
        raise
    except sqlite3.Error:
        db.rollback()
        raise HTTPException(status_code=500,detail="Database operation failed.")
    
@app.get("/expenses",response_model=list[ExpenseOut])
def get_all_expenses(db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("SELECT * FROM expenses")
        records = cursor.fetchall()
        if not records:
            return []
        return [ExpenseOut(
            expense_id=record["expense_id"],
            title=record["title"],
            amount=record["amount"],
            category=record["category"],
            description=record["description"],
            expense_date=record["expense_date"]
        ) for record in records]
    except HTTPException:
        db.rollback()
        raise
    except sqlite3.Error:
        db.rollback()
        raise HTTPException(status_code=500,detail="Database operation failed.")

# Exercise 2 – Expense Filtering API (5 marks)
@app.get("/expenses/category/{category}",response_model=list[ExpenseOut])
def get_category_wise_expenses(category: str,db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("SELECT * FROM expenses WHERE category = ?",(category,))
        records = cursor.fetchall()
        if not records:
            return []
        return [ExpenseOut(
            expense_id=record["expense_id"],
            title=record["title"],
            amount=record["amount"],
            category=record["category"],
            description=record["description"],
            expense_date=record["expense_date"]
        ) for record in records]
    except HTTPException:
        db.rollback()
        raise
    except sqlite3.Error:
        db.rollback()
        raise HTTPException(status_code=500,detail="Database operation failed.")
    
@app.get("/expenses/date/{expense_date}",response_model=list[ExpenseOut])
def get_date_wise_expenses(expense_date: str,db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("SELECT * FROM expenses WHERE expense_date = ?",(expense_date,))
        records = cursor.fetchall()
        if not records:
            return []
        return [ExpenseOut(
            expense_id=record["expense_id"],
            title=record["title"],
            amount=record["amount"],
            category=record["category"],
            description=record["description"],
            expense_date=record["expense_date"]
        ) for record in records]
    except HTTPException:
        db.rollback()
        raise
    except sqlite3.Error:
        db.rollback()
        raise HTTPException(status_code=500,detail="Database operation failed.")
    
@app.get("/expenses/minimum/{amount}",response_model=list[ExpenseOut])
def get_amount_wise_expenses(amount:float,db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("SELECT * FROM expenses WHERE amount >= ?",(amount,))
        records = cursor.fetchall()
        if not records:
            return []
        return [ExpenseOut(
            expense_id=record["expense_id"],
            title=record["title"],
            amount=record["amount"],
            category=record["category"],
            description=record["description"],
            expense_date=record["expense_date"]
        ) for record in records]
    except HTTPException:
        db.rollback()
        raise
    except sqlite3.Error:
        db.rollback()
        raise HTTPException(status_code=500,detail="Database operation failed.")

@app.get("/expenses/{expense_id}",response_model=ExpenseOut)
def get_expense(expense_id: int,db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("SELECT * FROM expenses WHERE expense_id = ?",(expense_id,))
        record = cursor.fetchone()
        if not record:
            raise HTTPException(status_code=404,detail="Expense not found.")
        return ExpenseOut(
            expense_id=record["expense_id"],
            title=record["title"],
            amount=record["amount"],
            category=record["category"],
            description=record["description"],
            expense_date=record["expense_date"]
        )
    except HTTPException:
        db.rollback()
        raise
    except sqlite3.Error:
        db.rollback()
        raise HTTPException(status_code=500,detail="Database operation failed.")
    
# Task 4 – Update and delete expenses
@app.put("/expenses/{expense_id}",response_model=ExpenseOut)
def update_expense(expense_id:int,update_obj:ExpenseUpdate,db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("""
            UPDATE expenses SET 
                title = ?, amount = ?, category = ?, description = ?, expense_date = ? 
            WHERE expense_id = ?
        """,(update_obj.title,update_obj.amount,update_obj.category,
             update_obj.description,update_obj.expense_date, expense_id))
        if cursor.rowcount == 0:
            db.rollback()
            raise HTTPException(status_code=404,detail="Expense not found.")
        db.commit()
        cursor.execute("SELECT * FROM expenses WHERE expense_id = ?", (expense_id,))
        record = cursor.fetchone()
        return ExpenseOut(
            expense_id=expense_id,
            title=record["title"],
            amount=record["amount"],
            category=record["category"],
            description=record["description"],
            expense_date=record["expense_date"]
        )
    except HTTPException:
        db.rollback()
        raise
    except sqlite3.Error:
        db.rollback()
        raise HTTPException(status_code=500,detail="Database operation failed.")
    
@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int,db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("DELETE FROM expenses WHERE expense_id = ?", (expense_id,))
        if cursor.rowcount == 0:
            db.rollback()
            raise HTTPException(status_code=404,detail="Expense not found.")
        db.commit()
        return {
            "message": "Expense deleted successfully",
        }
    except HTTPException:
        db.rollback()
        raise
    except sqlite3.Error:
        db.rollback()
        raise HTTPException(status_code=500,detail="Database operation failed.")
    

# Exercise 1 – Expense Category Management
@app.post("/categories",response_model=Category)
def create_category(obj: Category,db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("SELECT category_name FROM categories WHERE category_name = ?",(obj.category_name,))
        result = cursor.fetchone()
        if result:
            raise HTTPException(status_code=409,detail="Category already exists.")
        cursor.execute("""
            INSERT INTO categories VALUES (?,?)
        """,(obj.category_id,obj.category_name))
        db.commit()
        return obj
    except HTTPException:
        db.rollback()
        raise
    except sqlite3.Error:
        db.rollback()
        raise HTTPException(status_code=500,detail="Database operation failed.")
    
@app.get("/categories",response_model=list[Category])
def get_all_categories(db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("SELECT * FROM categories")
        records = cursor.fetchall()
        if not records:
            return []
        return [Category(
            category_id=record["category_id"],category_name=record["category_name"]
            ) for record in records]
    except HTTPException:
        db.rollback()
        raise
    except sqlite3.Error:
        db.rollback()
        raise HTTPException(status_code=500,detail="Database operation failed.")
    
@app.delete("/categories/{category_id}")
def delete_category(category_id: int,db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("DELETE FROM categories WHERE category_id = ?",(category_id,))
        if cursor.rowcount == 0:
            db.rollback()
            raise HTTPException(status_code=404,detail="Category not found.")
        db.commit()
        return {"message":"Category deleted successfully."}
    except HTTPException:
        db.rollback()
        raise
    except sqlite3.Error:
        db.rollback()
        raise HTTPException(status_code=500,detail="Database operation failed.")
       
# Exercise 3 – Monthly Expense Report
@app.get("/reports/monthly/{year}/{month}")
def get_expense_report(year:int,month:int,db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("""
            SELECT 
                COALESCE(SUM(amount), 0),
                COUNT(*),
                COALESCE(AVG(amount), 0),
                COALESCE(MAX(amount), 0),
                COALESCE(MIN(amount), 0)
            FROM expenses WHERE strftime('%Y-%m', expense_date) = ?
        """,(f"{year:04d}-{month:02d}",))
        result = cursor.fetchone()
        return {
            "total_expenses": result[0],
            "total_transactions": result[1],
            "average_expense": result[2],
            "highest_expense": result[3],
            "lowest_expense": result[4]
        }
    except HTTPException:
        db.rollback()
        raise
    except sqlite3.Error:
        db.rollback()
        raise HTTPException(status_code=500,detail="Database operation failed.")
    
# Day 26 assessment
# Q1. FastAPI dependency injection
# - What is dependency injection?
# - What is the purpose of Depends()?
# - What is the benefit of using a reusable database connection dependency?
# Answer: Dependency injection helps reuse common resources, reduces repeated code, and allows FastAPI to manage setup and cleanup consistently. 
# Depends() allows FastAPI to execute a reusable function and provide its result to an endpoint.

# Q2. Database connection management
# Explain the difference between:
# - return
# - yield
# - try
# - finally
# Why is yield useful when managing database connections in FastAPI?
# Answer: return will return the value to function called. yield will provides the connection to the endpoint.
# try is used to execute code & raise error if required. finally will be executed after try & except code run completes.
# Ex: def get_db():
#     connection = sqlite3.connect("expenses.db")
#     try:
#         yield connection
#     finally:
#         connection.close()

# Q3. Pydantic models
# Explain:
# - BaseModel
# - Field()
# - gt=0
# - min_length
# - response_model
# Ans: BaseModel is used to define model class. Field is used to define conditions on field(field verification).
# gt=0 is used to check value is greater than 0 otherwise gives error. min_length is used to define minimum length required for the field.
# response_model is used to define response type in fastAPI.
# Ex: class ExpenseCreate(BaseModel):
#         title: str = Field(min_length=2)
#         amount: float = Field(gt=0)
#         category: str = Field(min_length=2)
#         description: str | None = None
#         expense_date: str = Field(min_length=2)
# @app.get("/expenses/date/{expense_date}",response_model=list[ExpenseOut])

# Q4. REST API and HTTP methods
# Explain the difference between:
# - POST
# - GET
# - PUT
# - PATCH
# - DELETE
# Give one practical example for each.
# Ans: Method:Purpose:Example
# GET:Retrieve data:Get all employees
# POST:Create data:Add employee
# PUT:Update data:Update employee
# PATCH:updates only specific fields of a resource:Update employee salary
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
# @app.patch("/employees/{employee_id}")
# def update_salary(employee_id: int,new_salary:float):
#     pass
# @app.delete("/employees/{employee_id}")
# def delete_employee(employee_id: int):
#     pass

# Q5. Error handling
# What is the purpose of HTTPException?
# Explain when you would use:
# - HTTP 400
# - HTTP 404
# - HTTP 422
# - HTTP 500
# Ans: Use of HTTPException is to raise error when user request some data using http request.
# HTTP 400:Bad Request: When there is invalid request sent.
# HTTP 404:Not Found: When no data found in database.
# HTTP 422:Validation Error: When Invalid Pydantic input found.
# HTTP 500:Internal Server Error: When Unexpected server error occur.