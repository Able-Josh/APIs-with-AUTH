from fastapi import FastAPI, HTTPException, status, Depends
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel
import json
import jwt

auth = OAuth2PasswordBearer(tokenUrl="login")
app = FastAPI()
SECRET_KEY = "AB12CD34EF56GH78IJ80"
ALGORITHM = "HS256"

def load_students():
    try:
        with open("students.json","r") as studs:
            students = json.load(studs)
            return students
    except:
        print("Error loading students")
        return []
    
def save_students(students):
    with open("students.json","w") as studs:
        json.dump(students,studs)

students = load_students()

        
class Student(BaseModel):
    username:str
    password:str
    grades:list
    

@app.post("/register")
def register(student:Student):
    username = student.username
    password = student.password
    grades = student.grades
    payload = {"password":password}
    password = jwt.encode(payload=payload, key = SECRET_KEY, algorithm=ALGORITHM)
    for item in students:
        if item.get("username") == username:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User already exist.")
    student_data = {
        "username":username,
        "password": password,
        "grades":grades
    }
    students.append(student_data)
    save_students(students)
    return {"message":f"{username} registered successfully."}
class UserLogin(BaseModel):
    username:str
    password:str
@app.post("/login")
def login(details:UserLogin):
    username = details.username
    password = details.password
    # payload = {"password":password}
    # password = jwt.encode(payload=payload, key=SECRET_KEY, algorithm=ALGORITHM)

    token_payload = {"username":username}
    token = jwt.encode(payload=token_payload, key=SECRET_KEY, algorithm=ALGORITHM)

    for item in students:
        if item.get("username") == username:
            db_password = item.get("password")
            password_payload = jwt.decode(jwt=db_password, key=SECRET_KEY, algorithms=[ALGORITHM])
            if password_payload.get("password") == password:
                return {
                    "token":token, "token_type":"bearer", "message":"Login successful"
                }
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Incorrect Password entered.")
    raise HTTPException(status_code=401,detail="User not found.")

@app.get("/grades")
def get_grades(token=Depends(auth)):
    try:
        payload = jwt.decode(jwt=token, key=SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.exceptions.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")
    username = payload.get("username")
    for item in students:
        if item.get("username") == username:
            if not item.get("grades"):
                return {"message":"No result found."}
            grades = item.get("grades")
            return {
                "username": username,
                "grades": grades
            }



