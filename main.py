from fastapi import FastAPI, HTTPException
import json
from pathlib import Path

app = FastAPI(title="Leave Request Management System", swagger_ui_parameters={"syntaxHighlight": False})

MANAGERS_FILE = Path("managers.json")

def load_managers():
    with open(MANAGERS_FILE) as file:
        managers = json.load(file)
        return managers

def save_managers(managers):
    # "W" means write mode
    with open(MANAGERS_FILE, "w") as file:
        json.dump(managers, file, indent=4)

@app.get("/managers")
def get_managers():
    return load_managers()

@app.get("/managers/{manager_id}")
def get_manager(manager_id: int):
    managers = load_managers()

    for manager in managers:
        if manager["manager_id"] == manager_id:
            return manager
        
    raise HTTPException(status_code=404, detail="Manager not found")

@app.post("/managers")
def add_manager(manager: dict):
    managers = load_managers()
    for existing_manager in managers:
        if existing_manager["manager_id"] == manager["manager_id"]:
            raise HTTPException(status_code=400, detail="Manager with this ID already exists")


    managers.append(manager)
    
    save_managers(managers)
