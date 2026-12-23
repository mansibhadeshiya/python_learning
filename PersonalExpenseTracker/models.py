from pydantic import BaseModel,Field
# Task 2 – Pydantic models
class ExpenseCreate(BaseModel):
    title: str = Field(min_length=2)
    amount: float = Field(gt=0)
    category: str = Field(min_length=2)
    description: str | None = None
    expense_date: str = Field(min_length=2)
class ExpenseUpdate(BaseModel):
    title: str = Field(min_length=2)
    amount: float = Field(gt=0)
    category: str = Field(min_length=2)
    description: str | None = None
    expense_date: str = Field(min_length=2)
class ExpenseOut(ExpenseCreate):
    expense_id: int
    user_id: int
class ResponseExpense(ExpenseOut):
    message: str
class Category(BaseModel):
    category_id: int
    category_name: str

class UserCreate(BaseModel):
    username: str
    email: str
    password: str
class TokenResponse(BaseModel):
    access_token: str
    token_type: str
class TokenData(BaseModel):
    username: str | None = None
class User(BaseModel):
    user_id: int
    username: str
    email: str
class UserInDB(User):
    hashed_password: str

