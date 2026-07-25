"""Suite for the TaskFlow API — all green on main."""
import pytest
from fastapi.testclient import TestClient

from app.main import app, _tasks

client = TestClient(app)


@pytest.fixture(autouse=True)
def _clear_store():
    _tasks.clear()
    yield
    _tasks.clear()


def test_create_with_due():
    r = client.post("/tasks", json={"title": "pay rent", "priority": 1, "due": "2026-08-01"})
    assert r.status_code == 201
    assert r.json()["due"] == "2026-08-01"


def test_create_without_due():
    # `due` is optional — omitting it must not error.
    r = client.post("/tasks", json={"title": "buy milk", "priority": 2})
    assert r.status_code == 201
    body = r.json()
    assert body["due"] is None
    assert body["priority"] == 2


def test_default_priority():
    r = client.post("/tasks", json={"title": "no priority given"})
    assert r.status_code == 201
    assert r.json()["priority"] == 3


def test_sort_by_priority():
    client.post("/tasks", json={"title": "low", "priority": 5})
    client.post("/tasks", json={"title": "high", "priority": 1})
    r = client.get("/tasks?sort=priority")
    assert [t["priority"] for t in r.json()] == [1, 5]
