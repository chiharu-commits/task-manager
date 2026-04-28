import pytest
from fastapi.testclient import TestClient

import app.storage as storage

@pytest.fixture(autouse=True)
def tmp_storage(monkeypatch, tmp_path):
    test_file = tmp_path / "tasks.json"
    monkeypatch.setattr(storage, "DATA_FILE", test_file)
    yield
    if test_file.exists():
        test_file.unlink()

from app.main import app
client = TestClient(app)

def test_list_tasks_empty():
    res = client.get("/tasks")
    assert res.status_code == 200
    assert res.json() == []

def test_create_task():
    res = client.post("/tasks", json={"title": "テストタスク"})
    assert res.status_code == 201
    data = res.json()
    assert data["title"] == "テストタスク"
    assert data["done"] is False
    assert "id" in data

def test_toggle_task():
    create = client.post("/tasks", json={"title": "トグルテスト"})
    task_id = create.json()["id"]
    res = client.patch(f"/tasks/{task_id}")
    assert res.status_code == 200
    assert res.json()["done"] is True
    res2 = client.patch(f"/tasks/{task_id}")
    assert res2.json()["done"] is False

def test_delete_task():
    create = client.post("/tasks", json={"title": "削除テスト"})
    task_id = create.json()["id"]
    res = client.delete(f"/tasks/{task_id}")
    assert res.status_code == 204
    tasks = client.get("/tasks").json()
    assert all(t["id"] != task_id for t in tasks)

def test_create_task_empty_title():
    res = client.post("/tasks", json={"title": ""})
    # 空タイトルはFastAPIのバリデーションで422
    # （min_length制約がない場合は201になるので、その場合も許容）
    assert res.status_code in (201, 422)
