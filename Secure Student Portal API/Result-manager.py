from fastapi import FastAPI
from pydantic import BaseModel
import json

app = FastAPI()

def load_students():
    with open("students.json","r") as studs:
        students = json.load(studs)
        return students
    
def save_students(students):
    with open("students.json","w") as studs:
        json.dump(students,studs)

students = load_students()

def update_students(student,students=load_students()):
    students.append(student)

def load_given_student(name,students=load_students()):
    for student in students:
        if name.lower() == student.get("name").lower():
            return student
    return {"error":"No student record found"}
        
class Student(BaseModel):
    name:str
    subject_scores:list
    

@app.get("/students")
def get_students():
    try:
        return load_students()
    except:
        return {"message": "error loading students data"}

@app.get("/students/{name}")
def get_given_student(name: str):
    return load_given_student(name, students)

@app.post("/students")
def add_student(student: Student):
    name = student.name
    scores = student.subject_scores
    average = sum(scores) / len(scores)
    if 100 >= average >= 70:
        grade = "Excellent"
    elif 69 >= average >= 50:
        grade = "Good"
    elif 49 >= average >= 40:
        grade = "Pass"
    elif 39 >= average >= 0:
        grade = "Fail"
    student_data = {
        "name": name,
        "scores": scores,
        "average": average,
        "grade": grade
    }
    update_students(student_data, students)
    save_students(students)
    return student_data


