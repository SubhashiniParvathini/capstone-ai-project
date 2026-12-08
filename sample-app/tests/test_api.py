from fastapi.testclient import TestClient


def test_task_crud(tmp_path, monkeypatch):
    import app as task_app
    monkeypatch.setattr(task_app, "DB_PATH", tmp_path / "test.db")
    task_app.init_db()
    client = TestClient(task_app.app)

    created = client.post("/tasks", json={"title": "Prepare capstone", "description": "Build agent workflow"})
    assert created.status_code == 201
    task_id = created.json()["id"]
    assert created.json()["completed"] is False

    listed = client.get("/tasks")
    assert listed.status_code == 200
    assert len(listed.json()) == 1

    updated = client.patch(f"/tasks/{task_id}", json={"completed": True})
    assert updated.status_code == 200
    assert updated.json()["completed"] is True

    deleted = client.delete(f"/tasks/{task_id}")
    assert deleted.status_code == 204
    missing = client.get(f"/tasks/{task_id}")
    assert missing.status_code == 404
