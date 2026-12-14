from pydantic import BaseModel, Field, EmailStr

class Employee(BaseModel):
    employee_name: str = Field(min_length=1)
    email: EmailStr = Field(min_length=1)
    department: str
    experience: int = Field(ge=0)
    monthly_salary: float = Field(gt=0)

class EmployeeOut(Employee):
    employee_id: int

class Student(BaseModel):
    student_id: int 
    student_name: str = Field(min_length=1)
    email: EmailStr
    marks: int = Field(ge=0,le=100)

class Product(BaseModel):
    product_id: int
    product_name: str = Field(min_length=1)
    category: str
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)

class ProductUpdate(BaseModel):
    price: int
    quantity: int