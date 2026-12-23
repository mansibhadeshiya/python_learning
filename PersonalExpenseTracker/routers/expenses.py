import sqlite3
from fastapi import HTTPException, Depends, APIRouter, Query
from typing import Annotated, List
from database import get_db
from routers.auth import get_current_user
from models import User,ResponseExpense,ExpenseCreate,ExpenseOut,ExpenseUpdate

router = APIRouter(prefix="/expenses",tags=["expenses"])
@router.post("",response_model=ResponseExpense)
def add_expenses(obj: ExpenseCreate,current_user: Annotated[User,Depends(get_current_user)],db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("""
            INSERT INTO expenses (
                user_id,title,amount,category,description,expense_date
            ) VALUES (?,?,?,?,?,?)
        """,(current_user.user_id,obj.title,obj.amount,obj.category,obj.description,obj.expense_date))
        db.commit()
        new_id = cursor.lastrowid
        return ResponseExpense(message="Expense created successfully",
                               expense_id=new_id,
                               user_id=current_user.user_id,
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
    
@router.get("",response_model=list[ExpenseOut])
def get_all_expenses(current_user: Annotated[User,Depends(get_current_user)],db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("SELECT * FROM expenses WHERE user_id = ?",(current_user.user_id,))
        records = cursor.fetchall()
        if not records:
            return []
        return [ExpenseOut(
            expense_id=record["expense_id"],
            user_id=record["user_id"],
            title=record["title"],
            amount=record["amount"],
            category=record["category"],
            description=record["description"],
            expense_date=record["expense_date"]
        ) for record in records]
    except HTTPException:
        raise
    except sqlite3.Error:
        raise HTTPException(status_code=500,detail="Database operation failed.")

@router.get("/summary")
def get_expense_report(current_user: Annotated[User,Depends(get_current_user)],db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("""
            SELECT
                COUNT(*),
                COALESCE(SUM(amount), 0),
                COALESCE(AVG(amount), 0),
                COALESCE(MAX(amount), 0),
                COALESCE(MIN(amount), 0)
            FROM expenses WHERE user_id = ?
        """,(current_user.user_id,))
        result = cursor.fetchone()
        return {
            "total_expenses": result[0],
            "total_amount":result[1],
            "average_expense": result[2],
            "highest_expense": result[3],
            "lowest_expense": result[4]
        }
    except HTTPException:
        raise
    except sqlite3.Error:
        raise HTTPException(status_code=500,detail="Database operation failed.")

@router.get("/{expense_id}",response_model=ExpenseOut)
def get_expense(expense_id: int,current_user: Annotated[User,Depends(get_current_user)],db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("SELECT * FROM expenses WHERE expense_id = ? AND user_id = ?",
                       (expense_id,current_user.user_id))
        record = cursor.fetchone()
        if not record:
            raise HTTPException(status_code=404,detail="Expense not found.")
        return ExpenseOut(
            expense_id=record["expense_id"],
            user_id=record["user_id"],
            title=record["title"],
            amount=record["amount"],
            category=record["category"],
            description=record["description"],
            expense_date=record["expense_date"]
        )
    except HTTPException:
        raise
    except sqlite3.Error:
        raise HTTPException(status_code=500,detail="Database operation failed.")

@router.put("/{expense_id}",response_model=ExpenseOut)
def update_expense(expense_id:int,update_obj:ExpenseUpdate,current_user: Annotated[User,Depends(get_current_user)],db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("""
            UPDATE expenses SET 
                title = ?, amount = ?, category = ?, description = ?, expense_date = ? 
            WHERE expense_id = ? AND user_id = ?
        """,(update_obj.title,update_obj.amount,update_obj.category,update_obj.description,
             update_obj.expense_date, expense_id, current_user.user_id))
        if cursor.rowcount == 0:
            db.rollback()
            raise HTTPException(status_code=404,detail="Expense not found.")
        db.commit()
        cursor.execute("SELECT * FROM expenses WHERE expense_id = ?", (expense_id,))
        record = cursor.fetchone()
        return ExpenseOut(
            expense_id=expense_id,
            user_id=record["user_id"],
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
    
@router.delete("/{expense_id}")
def delete_expense(expense_id: int,current_user: Annotated[User,Depends(get_current_user)],db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("DELETE FROM expenses WHERE expense_id = ? AND user_id = ?",
                        (expense_id,current_user.user_id))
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

@router.get("/reports/category-wise")
def get_catery_wise_report(current_user: Annotated[User,Depends(get_current_user)],db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("""
            SELECT
                category,
                COALESCE(SUM(amount), 0),
                COUNT(*)
            FROM expenses
            WHERE user_id = ?
            GROUP BY category
        """, (current_user.user_id,))
        records = cursor.fetchall()
        return [{
            "category": record[0],
            "total_amount":record[1],
            "transactions":record[2]
        } for record in records]
    except HTTPException:
        raise
    except sqlite3.Error:
        raise HTTPException(status_code=500,detail="Database operation failed.")

@router.get("/reports/monthly-comparison")
def get_monthly_comparison(year:int,month:int,current_user: Annotated[User,Depends(get_current_user)],db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("""
            SELECT COALESCE(SUM(amount), 0)
            FROM expenses
            WHERE user_id = ?
            AND strftime('%Y-%m', expense_date) = ?
        """, (
            current_user.user_id,
            f"{year:04d}-{month:02d}"
        ))
        result = cursor.fetchone()
        return {"monthly_report":result[0]}
    except HTTPException:
        raise
    except sqlite3.Error:
        raise HTTPException(status_code=500,detail="Database operation failed.")

@router.get("/history")
def get_expense_history(
    current_user: Annotated[User,Depends(get_current_user)],
    skip: int = Query(0, ge=0),limit: int = Query(10, gt=0, le=100),db=Depends(get_db)):
    try:
        cursor = db.cursor()
        cursor.execute("""
            SELECT *
            FROM expenses
            WHERE user_id = ?
            ORDER BY expense_date DESC
            LIMIT ? OFFSET ?
        """, (
            current_user.user_id,
            limit,
            skip
        ))
        records = cursor.fetchall()
        if not records:
            return []
        return records
    except HTTPException:
        raise
    except sqlite3.Error:
        raise HTTPException(status_code=500,detail="Database operation failed.")
