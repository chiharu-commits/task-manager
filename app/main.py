from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
from app.models import Task, TaskCreate
import app.storage as storage

app = FastAPI(title="タスク管理アプリ")

STATIC_DIR = Path(__file__).parent.parent / "static"

@app.get("/")
def index():
    return FileResponse(STATIC_DIR / "index.html")

@app.get("/tasks")
def list_tasks():
    return storage.load()

@app.post("/tasks", status_code=201)
def create_task(body: TaskCreate):
    tasks = storage.load()
    task = Task.new(body.title)
    tasks.append(task.model_dump())
    storage.save(tasks)
    return task

@app.patch("/tasks/{task_id}")
def toggle_task(task_id: str):
    tasks = storage.load()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = not t["done"]
            storage.save(tasks)
            return t
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: str):
    tasks = storage.load()
    original_count = len(tasks)
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == original_count:
        raise HTTPException(status_code=404, detail="Task not found")
    storage.save(new_tasks)
