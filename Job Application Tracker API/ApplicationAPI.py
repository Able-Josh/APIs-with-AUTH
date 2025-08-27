from fastapi import FastAPI
from pydantic import BaseModel
from typing import Annotated, Literal
import file_handler

app = FastAPI()
try:
    applied = file_handler.load_applications()
except:
    applied = []
pending = []

class JobApplication(BaseModel):
    name:str
    company:str
    position:str
    status:Annotated[Literal["pending", "accepted", "rejected"], 
        "Status can only be pending, accepted, or rejected"]

@app.post("/applications")
def post_applications(application:JobApplication):
    name = application.name
    company = application.company
    position = application.position
    status = application.status
    jobs = {
        "name": name,
        "company": company,
        "position": position,
        "status": status
    }
    applied.append(jobs)
    file_handler.save_applications(applied)
    return application

@app.get("/applications")
def get_applications():
    if applied == []:
        return {"message":"No Job applications were found."}
    return applied

@app.get("/applications/search")
def pending_applications(status):
    for application in applied:
        if application.get("status") == status:
            pending.append(application)
    if pending == []:
        return {"message":"No pending applications found"}
    return pending