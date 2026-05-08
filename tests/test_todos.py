import pytest
from app import create_app, db

@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client

def test_get_empty_todos(client):
    res = client.get("/api/todos")
    assert res.status_code == 200
    assert res.json == []

def test_create_todo(client):
    res = client.post("/api/todos", json={"title": "Buy groceries", "priority": "high"})
    assert res.status_code == 201
    assert res.json["title"] == "Buy groceries"
    assert res.json["priority"] == "high"

def test_create_todo_no_title(client):
    res = client.post("/api/todos", json={})
    assert res.status_code == 400

def test_update_todo(client):
    create = client.post("/api/todos", json={"title": "Test"})
    todo_id = create.json["id"]
    res = client.put(f"/api/todos/{todo_id}", json={"completed": True})
    assert res.status_code == 200
    assert res.json["completed"] is True

def test_delete_todo(client):
    create = client.post("/api/todos", json={"title": "To delete"})
    todo_id = create.json["id"]
    res = client.delete(f"/api/todos/{todo_id}")
    assert res.status_code == 200

def test_stats(client):
    client.post("/api/todos", json={"title": "A", "priority": "high"})
    client.post("/api/todos", json={"title": "B", "priority": "low"})
    res = client.get("/api/todos/stats")
    assert res.json["total"] == 2
