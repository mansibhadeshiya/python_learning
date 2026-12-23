import sqlite3
from datetime import UTC, datetime, timedelta
from typing import Annotated
import jwt
from fastapi import FastAPI,HTTPException, Depends, APIRouter, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jwt.exceptions import InvalidTokenError
from pwdlib import PasswordHash
from database import get_db
from models import UserCreate,UserInDB,TokenData,TokenResponse,User

router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")
SECRET_KEY = "098740fe462883b259e3eecc21596d0518886c6410a650522c90dab39e6cd28e"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 10080 
# 1 week = 10080 mins
password_hash = PasswordHash.recommended()
def get_password_hash(password: str):
    return password_hash.hash(password)
def verify_password(password:str,hashed_password:str):
    return password_hash.verify(password,hashed_password)
def get_users_from_db(db=Depends(get_db)):
    cursor = db.cursor()
    cursor.execute("SELECT * FROM users")
    records = cursor.fetchall()
    if not records:
        return []
    return [UserInDB(
        user_id=record["user_id"],
        username=record["username"],
        email=record["email"],
        hashed_password=record["password"]
    ) for record in records]
def get_user(db, username: str):
    cursor = db.cursor()
    cursor.execute(
        "SELECT * FROM users WHERE username = ?",
        (username,)
    )
    record = cursor.fetchone()
    if not record:
        return None
    return UserInDB(
        user_id=record["user_id"],
        username=record["username"],
        email=record["email"],
        hashed_password=record["password"]
    )
def authenticate_user(db, username: str, password: str):
    user = get_user(db, username)
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user
def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(UTC) + expires_delta
    else:
        expire = datetime.now(UTC) + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt
async def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    db=Depends(get_db)
):
    credentials_exception = HTTPException(
        status_code=401,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        username = payload.get("sub")
        if username is None:
            raise credentials_exception
    except InvalidTokenError:
        raise credentials_exception
    user = get_user(db, username)
    if user is None:
        raise credentials_exception
    return User(
        user_id=user.user_id,
        username=user.username,
        email=user.email
    )
@router.post("/login")
async def login_for_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db=Depends(get_db)
) -> TokenResponse:
    user = authenticate_user(
    db,
    form_data.username,
    form_data.password
    )
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return TokenResponse(access_token=access_token, token_type="bearer")
@router.get("/profile")
async def read_users_me(
    current_user: Annotated[User, Depends(get_current_user)],
) -> User:
    return current_user
@router.post("/register", response_model=User)
def user_register(user: UserCreate, db=Depends(get_db)):
    try:
        if not user.username:
            raise ValueError("Username is required.")
        if not user.email:
            raise ValueError("Email is required.")
        if not user.password:
            raise ValueError("Password is required.")
        cursor = db.cursor()
        cursor.execute("SELECT email from users WHERE email=?",(user.email,))
        if cursor.fetchone():
            raise HTTPException(status_code=409,detail="Email already exists.")
        cursor.execute("""
            INSERT INTO users (
                username,email,password
            ) VALUES (?,?,?)
        """,(user.username,user.email,get_password_hash(user.password)))
        db.commit()
        new_id = cursor.lastrowid
        return User(
            # message="User created successfully",
                              user_id=new_id,
                              username=user.username,
                              email=user.email)
    except HTTPException:
        db.rollback()
        raise
    except sqlite3.Error:
        db.rollback()
        raise HTTPException(status_code=500,detail="Database operation failed.")
    except ValueError as err:
        raise HTTPException(status_code=500,detail=err)
