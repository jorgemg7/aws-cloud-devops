from fastapi import FastAPI
from pydantic import BaseModel
from database import SessionLocal
from models import Task

# 👇 PRIMERO creas la app
app = FastAPI()

# 👇 Luego defines el modelo
class TaskCreate(BaseModel):
    title: str

# 👇 Luego los endpoints
@app.post("/tasks")
def create_task(task: TaskCreate):
    db = SessionLocal()
    new_task = Task(title=task.title)
    db.add(new_task)
    db.commit()
    return {"message": "Task creada"}

@app.get("/tasks")
def get_tasks():
    db = SessionLocal()
    return db.query(Task).all()
