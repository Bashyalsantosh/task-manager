from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_task_lifecycle():
    created = client.post("/api/tasks", json={"title": "Learn CI"})
    assert created.status_code == 201
    url = f"/api/tasks/{created.json()['id']}"

    assert client.patch(url).json()["completed"] is True
    assert len(client.get("/api/tasks").json()) == 1
    assert client.delete(url).status_code == 204
    assert client.delete(url).status_code == 404
