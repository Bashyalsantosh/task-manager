from itertools import count

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
tasks: dict[int, dict] = {}
ids = count(1)


class NewTask(BaseModel):
    title: str = Field(min_length=1)


def find(task_id: int) -> dict:
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks[task_id]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/api/tasks")
def list_tasks():
    return list(tasks.values())


@app.post("/api/tasks", status_code=201)
def create_task(new: NewTask):
    task = {"id": next(ids), "title": new.title, "completed": False}
    tasks[task["id"]] = task
    return task


@app.patch("/api/tasks/{task_id}")
def complete_task(task_id: int):
    task = find(task_id)
    task["completed"] = True
    return task


@app.delete("/api/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    find(task_id)
    del tasks[task_id]
