import os
from contextlib import asynccontextmanager

import psycopg
from fastapi import FastAPI, HTTPException
from psycopg.rows import dict_row
from pydantic import BaseModel, Field


def query(sql: str, params: tuple = ()) -> list[dict]:
    with psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row) as conn:
        cur = conn.execute(sql, params)
        return cur.fetchall() if cur.description else []


@asynccontextmanager
async def lifespan(app: FastAPI):
    query(
        "CREATE TABLE IF NOT EXISTS tasks ("
        "id SERIAL PRIMARY KEY, "
        "title TEXT NOT NULL, "
        "completed BOOLEAN NOT NULL DEFAULT FALSE)"
    )
    yield


app = FastAPI(lifespan=lifespan)


class NewTask(BaseModel):
    title: str = Field(min_length=1)


def one(sql: str, params: tuple) -> dict:
    rows = query(sql, params)
    if not rows:
        raise HTTPException(status_code=404, detail="Task not found")
    return rows[0]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/api/tasks")
def list_tasks():
    return query("SELECT * FROM tasks ORDER BY id")


@app.post("/api/tasks", status_code=201)
def create_task(new: NewTask):
    return one("INSERT INTO tasks (title) VALUES (%s) RETURNING *", (new.title,))


@app.patch("/api/tasks/{task_id}")
def complete_task(task_id: int):
    return one("UPDATE tasks SET completed = TRUE WHERE id = %s RETURNING *", (task_id,))


@app.delete("/api/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    one("DELETE FROM tasks WHERE id = %s RETURNING id", (task_id,))
