from fastapi import FastAPI
from pydantic import BaseModel
import os
import datetime
import json

def load_notes():
    if os.path.exists("notes.json"):
        with open("notes.json","r") as file:
            return json.load(file)
    else:
        return []
    
notes = load_notes()

def save_note_to_file(title, body):
    new_notes = {
        "title": title,
        "body": body
    }
    notes.append(new_notes)
    with open("notes.json","w") as file:
        json.dump(notes, file)

app = FastAPI()

class Notes(BaseModel):
    title:str
    body:str

class NoteUpdate(BaseModel):
    body:str

@app.post("/notes")
def post_notes(notes:Notes):
    title = notes.title
    body = notes.body
    note_file = f"{title}.txt"
    if not os.path.exists(note_file):
        with open(note_file, "w") as file:
            file.write(f"Date: {datetime.datetime.now()}\n")
            file.write(f"-"*40 + "\n")
            file.write(f"Title: {title}\n")
            file.write("="*40 + "\n")
            file.write(f"Body:")
            file.write(f"{body}\n")
            file.write(f"-"*40 + "\n")
        save_note_to_file(title, body)
        return {"message": f"Note ({title}) created successfully"}

    else:
        return {"message": f"Note ({title}) already exists"}
    
@app.get("/notes/{title}")
def get_notes(title:str):
    for note in notes:
        if note["title"] == title:
            content = {
                "title": title,
                "body":note["body"]
            }
            return content
    return {"message": f"Note ({title}) does not exist"}

@app.post("/notes/{title}")
def update_notes(title:str, update:NoteUpdate):
    for note in notes:
        if note["title"] == title:
            note["body"] = update.body
            with open("notes.json","w") as file:
                json.dump(notes, file)
            note_file = f"{title}.txt"
            with open(note_file, "w") as file:
                file.write(f"Date: {datetime.datetime.now()}\n")
                file.write(f"-"*40 + "\n")
                file.write(f"Title: {title}\n")
                file.write("="*40 + "\n")
                file.write(f"Body:")
                file.write(f"{update.body}\n")
                file.write(f"-"*40 + "\n")
            return {"message": f"Note ({title}) updated successfully"}
    return {"message": f"Note ({title}) does not exist"}

@app.delete("/notes/{title}")
def delete_notes(title:str):
    for note in notes:
        if note["title"] == title:
            notes.remove(note)
            with open("notes.json","w") as file:
                json.dump(notes, file)
            note_file = f"{title}.txt"
            if os.path.exists(note_file):
                os.remove(note_file)
            return {"message": f"Note ({title}) deleted successfully"}
    return {"message": f"Note ({title}) does not exist"}

