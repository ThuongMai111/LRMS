from fastapi import FastAPI, HTTPException
import json
from pathlib import Path

app = FastAPI(title="Leave Request Management System")

MANAGERS_FILE = Path("managers.json")

def load_managers():
    with open(MANAGERS_FILE) as file:
        managers = json.load(file)
        return managers

managers = load_managers()
print(managers)

@app.get("/managers")
def get_managers():
    return load_managers()
