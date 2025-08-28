from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException, status, FastAPI
from pydantic import BaseModel, EmailStr
from typing import Annotated, Literal
import utils
import jwt

app = FastAPI()
auth = OAuth2PasswordBearer(tokenUrl="login")
SECRET_KEY = "123456789ABCDEFGHI"
ALGORITHM = "HS256"

users = utils.load_users()

class Admin(BaseModel):
    name: str
    price: float

class Userorder(BaseModel):
    id: int
    quantity: int

class UserLogin(BaseModel):
    role: Annotated[Literal["customer","admin"],"Choose between customer and admin"]
    email: EmailStr
    password: str

@app.post("/login")
def login(details:UserLogin):
    role = details.role
    email = details.email
    password = details.password
    payload = {
        "user_email": email,
        "role": role
    }

    if role == "customer":
        for user in users:
            if user.get("role") == "customer" and user.get("email") == email and user.get("password") == password:
                token = jwt.encode(payload=payload, key=SECRET_KEY, algorithm=ALGORITHM)
                return {"token": token, "token_type": "bearer"}
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid customer credentials")
    elif details.role == "admin":
        for user in users:
            if user.get("role") == "admin" and user.get("email") == email and user.get("password") == password:
                token = jwt.encode(payload=payload, key=SECRET_KEY, algorithm=ALGORITHM)
                return {"token": token, "token_type": "bearer"}
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid admin credentials")
    
@app.post("/register", status_code=status.HTTP_201_CREATED)
def register(details:UserLogin):
    role = details.role
    email = details.email
    password = details.password

    for user in users:
        if user.get("email") == email:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User already exists")
    
    new_user = {
        "role": role,
        "email": email,
        "password": password
    }
    users.append(new_user)
    utils.save_users(users)
    return {"message": "User registered successfully"}