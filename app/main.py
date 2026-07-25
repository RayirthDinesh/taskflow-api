"""TaskFlow — a tiny in-memory task API (FastAPI).

POST /tasks    create a task from a JSON body: {title, priority?, due?}
GET  /tasks    list tasks; ?sort=priority orders by ascending priority
"""
from fastapi import Body, FastAPI

app = FastAPI(title="TaskFlow")

# In-memory store. Reset by the test fixture between cases.
_tasks: list[dict] = []


@app.post("/tasks", status_code=201)
def create_task(payload: dict = Body(...)):
    """Create a task. `title` is required; `priority` and `due` are optional."""
    task = {
        "id": len(_tasks) + 1,
        "title": payload["title"],
        "priority": payload.get("priority", 3),
        "due": payload.get("due"),
    }
    _tasks.append(task)
    return task


@app.get("/tasks")
def list_tasks(sort: str | None = None):
    """Return all tasks, optionally sorted by ascending priority."""
    items = list(_tasks)
    if sort == "priority":
        items = sorted(items, key=lambda t: t["priority"])
    return items
