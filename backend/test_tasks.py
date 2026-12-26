from fastapi.testclient import TestClient

from main import app


def test_task_lifecycle():
    with TestClient(app) as client:
        created = client.post("/api/tasks", json={"title": "Learn CI"})
        assert created.status_code == 201
        task_id = created.json()["id"]
        url = f"/api/tasks/{task_id}"

        assert client.patch(url).json()["completed"] is True
        assert task_id in [t["id"] for t in client.get("/api/tasks").json()]
        assert client.delete(url).status_code == 204
        assert client.delete(url).status_code == 404
