from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel, EmailStr
from typing import Annotated, Literal
from datetime import datetime
import file_handler
import jwt


app = FastAPI()
auth = OAuth2PasswordBearer(tokenUrl="login")
user_db = file_handler.load_users()
SECRET_KEY = "123456789ABCDEFGHI"
ALGORITHM = "HS256"
try:
    applied = file_handler.load_applications()
except:
    applied = []

class JobApplication(BaseModel):
    job_title:str
    company:str
    date_applied = datetime.now().date()
    status:Annotated[Literal["pending", "accepted", "rejected"], 
        "Status can only be pending, accepted, or rejected"]


@app.post("/applications", status_code=status.HTTP_201_CREATED)
def post_applications(application: JobApplication, token=Depends(auth)):
    payload = jwt.decode(jwt=token, key=SECRET_KEY, algorithms=[ALGORITHM])
    email = payload.get("user_email")

    new_app = {
        "title": application.job_title,
        "Company": application.company,
        "Date": application.date_applied,
        "Status": application.status
    }

    for user in applied:
        if user.get("email") == email:
            user["applications"].append(new_app)
            file_handler.save_applications(applied)
            return {"message": "Application added", "application": new_app}

    applied.append({
        "email": email,
        "applications": [new_app]
    })
    file_handler.save_applications(applied)
    return {"message": "New user and application added", "application": new_app}

@app.get("/applications", status_code=status.HTTP_200_OK)
def get_applications(token=Depends(auth)):
    payload = jwt.decode(jwt=token, key=SECRET_KEY, algorithms=[ALGORITHM])
    email = payload.get("user_email")

    for user in applied:
        if user.get("email") == email:
            user_apps = user.get("applications")
            return {"applications": user_apps}
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="No job application found.")


class UserLogin(BaseModel):
    email: EmailStr
    password: str

@app.post("/login")
def login(details: UserLogin): 
    email = details.email
    password = details.password
    if email not in user_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="User not found.")
    for account in user_db:
        if email == account.get("email") and password == account.get("password"):
            payload = {
                "user_email":email
            }
            token = jwt.encode(payload=payload, key=SECRET_KEY, algorithm=ALGORITHM)
            return {"token": token, "token_type": "bearer"}
        elif email == account.get("email") and password != account.get("password"):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Incorrect password entered.")
        
class UserSignUp(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    email: EmailStr

@app.post("/signup", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def signup(details: UserSignUp):
    email = details.email
    password = details.password
    for account in user_db:
        if email == account.get("email"):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="User already exists.")
    new_user = {
        "email": email,
        "password": password
    }
    user_db.append(new_user)
    file_handler.save_users(user_db)
    return {"email": email, "message": "User registered successfully."}