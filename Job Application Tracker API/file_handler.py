import json

application = "applications.json"

def load_applications():
    with open(application, 'r') as file:
        return json.load(file)
    
    
def save_applications(applied_jobs):
    try:
        with open(application, 'w') as file:
            json.dump(applied_jobs, file, indent=4)
    except:
        return {"message": "Error saving job applications"}
    
def load_users():
    with open("users.json", 'r') as file:
        if not file:
            return []
        return json.load(file)
    
def save_users(users):
    try:
        with open("users.json", 'w') as file:
            json.dump(users, file)
    except:
        return []