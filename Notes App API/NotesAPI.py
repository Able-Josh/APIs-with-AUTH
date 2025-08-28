from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel
import os
import datetime
import json
import jwt

auth = OAuth2PasswordBearer(tokenUrl="login")
SECRET_KEY = "12345678ABCDEFGHI"
ALGORITHM = "HS256"
def load_notes():
    if os.path.exists("notes.json"):
        with open("notes.json","r") as file:
            return json.load(file)
    else:
        return []
    
notes = load_notes()

def save_note_to_file(notes):
    with open("notes.json","w") as file:
        json.dump(notes, file)



app = FastAPI()

class Notes(BaseModel):
    title:str
    body:str

class NoteUpdate(BaseModel):
    body:str

class UserLogin(BaseModel):
    username:str
    password:str

@app.post("/login")
def login(details:UserLogin):
    username = details.username.lower()
    password = details.password 
    for user in notes:
        if user.get("username") == username and user.get("password") == password:
            payload = {
                "username": username
            }
            token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
            return {"token": token,"username": username,"message": "Login successful"}
        elif user.get("username") == username and user.get("password") != password:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect password")
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

@app.post("/register")
def register(details:UserLogin):
    username = details.username.lower()
    password = details.password 
    for user in notes:
        if user.get("username") == username:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User already exists")
    new_user = {
        "username": username,
        "password": password,
        "notes": []
    }
    notes.append(new_user)
    with open("notes.json","w") as file:
        json.dump(notes, file)
    return {"message": "User registered successfully", "username": username}
@app.post("/notes")
def post_notes(note_data: Notes, token=Depends(auth)):
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    if not payload:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    title = note_data.title
    body = note_data.body
    new_note = {
        "title": title,
        "body": body
    }
    for user in notes:
        if user["username"] == payload.get("username"):
            user["notes"].append(new_note)
            save_note_to_file(notes)
            note_file = f"{title}.txt"
            if os.path.exists(note_file):
                note_file = f"{title}(1).txt"
            with open(note_file, "w") as file:
                file.write(f"Author: {payload.get('username')}\n")
                file.write(f"Date: {datetime.datetime.now()}\n")
                file.write(f"-"*40 + "\n")
                file.write(f"Title: {title}\n")
                file.write("="*40 + "\n")
                file.write(f"Body:")
                file.write(f"{body}\n")
                file.write(f"-"*40 + "\n")
            return {"message": f"Note ({title}) created successfully"}

            
@app.get("/notes")
def get_notes(token = Depends(auth)):
    payload = jwt.decode(jwt=token, key=SECRET_KEY, algorithms=[ALGORITHM])
    username = payload.get("username")
    for note in notes:
        if note.get("username") == username:
            if not note.get("notes"):
                return {"message":"No notes found for this user."}
            user_notes = note.get("notes")
            return user_notes