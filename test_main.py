from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import main
from database import Base

test_engine = create_engine("sqlite:///./test.db", connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(bind = test_engine)
Base.metadata.create_all(bind = test_engine)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

main.app.dependency_overrides[main.get_db] = override_get_db
client = TestClient(main.app)

def clear_users():
    db = TestingSessionLocal()
    db.query(main.User).delete()
    db.commit()
    db.close()

def test_creat_user_ok():
    clear_users()
    resp = client.post("/users", json={"name":"张三","age":20})
    assert resp.status_code ==201
    body = resp.json()
    assert body["name"] == "张三"
    assert body["age"] == 20
    assert body["id"] == 1

def test_creat_user_missing_age():
    clear_users()
    resp = client.post("/users", json={"name":"张三"})
    assert resp.status_code == 422

def test_get_user_ok():
    clear_users()
    client.post("/users", json={"name": "张三", "age": 20})
    resp = client.get("/users/1")
    assert resp.status_code == 200
    assert resp.json()["id"] == 1
    assert resp.json()["name"] == "张三"
    assert resp.json()["age"] == 20

def test_get_user_error():
    clear_users()
    resp = client.get("/users/999")
    assert resp.status_code == 404

def test_get_users_ok():
    clear_users()
    resp = client.get("/users")
    assert resp.status_code == 200
    assert resp.json() == []

def test_get_users_two():
    clear_users()
    client.post("/users", json={"name": "张三", "age": 20})
    client.post("/users", json={"name": "李四", "age": 22})
    resp = client.get("/users")
    assert resp.status_code == 200
    assert len(resp.json()) == 2

def test_delete_user_ok():
    clear_users()
    client.post("/users", json={"name": "张三", "age": 20})
    resp = client.delete("/users/1")
    assert resp.status_code == 200
    assert client.get("/users/1").status_code == 404

def test_delete_user_error():
    clear_users()
    client.post("/users", json={"name": "张三", "age": 20})
    resp = client.delete("/users/999")
    assert resp.status_code == 404