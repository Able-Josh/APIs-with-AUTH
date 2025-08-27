import json

application = "applications.json"

def load_applications():
    with open(application, 'r') as file:
        return json.load(file)
    
    
def save_applications(applied_jobs):
    try:
        with open(application, 'w') as file:
            json.dump(applied_jobs, file)
    except:
        return {"message": "Error saving job applications"}