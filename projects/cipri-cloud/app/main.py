"""CIPRI CLOUD: small REST API with explicit domain boundaries."""
from datetime import datetime, timezone
from typing import Literal
from uuid import uuid4
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="CIPRI CLOUD API", version="1.0.0", description="Task service reference implementation")

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=160)
    description: str = Field(default="", max_length=2000)

class Task(BaseModel):
    id: str
    title: str
    description: str
    status: Literal["open", "in_progress", "done"] = "open"
    created_at: datetime

class TaskStatusUpdate(BaseModel):
    status: Literal["open", "in_progress", "done"]

_tasks: dict[str, Task] = {}

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "cipri-cloud"}

@app.post("/api/v1/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate) -> Task:
    task = Task(id=str(uuid4()), title=payload.title.strip(), description=payload.description,
                created_at=datetime.now(timezone.utc))
    if not task.title:
        raise HTTPException(422, "Title cannot contain only whitespace")
    _tasks[task.id] = task
    return task

@app.get("/api/v1/tasks", response_model=list[Task])
def list_tasks() -> list[Task]:
    return sorted(_tasks.values(), key=lambda item: item.created_at)

@app.get("/api/v1/tasks/{task_id}", response_model=Task)
def get_task(task_id: str) -> Task:
    if task_id not in _tasks:
        raise HTTPException(404, "Task not found")
    return _tasks[task_id]

@app.patch("/api/v1/tasks/{task_id}", response_model=Task)
def update_task(task_id: str, payload: TaskStatusUpdate) -> Task:
    if task_id not in _tasks:
        raise HTTPException(404, "Task not found")
    updated = _tasks[task_id].model_copy(update={"status": payload.status})
    _tasks[task_id] = updated
    return updated

@app.delete("/api/v1/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: str) -> None:
    if _tasks.pop(task_id, None) is None:
        raise HTTPException(404, "Task not found")
