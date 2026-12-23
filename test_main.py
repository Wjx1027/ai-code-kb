from fastapi.testclient import TestClient
import main

client = TestClient(main.app)

def test_creat_user_ok():
    main.users.clear()
    main.next_id = 1
    resp = client.post("/users", json={"name":"张三","age":20})
    assert resp.status_code ==201
    body = resp.json()
    assert body["name"] == "张三"
    assert body["age"] == 20
    assert body["id"] == 1

def test_creat_user_missing_age():
    main.users.clear()
    main.next_id = 1
    resp = client.post("/users", json={"name":"张三"})
    assert resp.status_code == 422

def test_get_user_ok():
    main.users.clear()
    main.next_id = 1
    client.post("/users", json={"name": "张三", "age": 20})
    resp = client.get("/users/1")
    assert resp.status_code == 200
    assert resp.json()["id"] == 1
    assert resp.json()["name"] == "张三"
    assert resp.json()["age"] == 20

def test_get_user_error():
    main.users.clear()
    main.next_id = 1
    resp = client.get("/users/999")
    assert resp.status_code == 404

def test_get_users_ok():
    main.users.clear()
    main.next_id = 1
    resp = client.get("/users")
    assert resp.status_code == 200
    assert resp.json() == []

def test_get_users_two():
    main.users.clear()
    main.next_id = 1
    client.post("/users", json={"name": "张三", "age": 20})
    client.post("/users", json={"name": "李四", "age": 22})
    resp = client.get("/users")
    assert resp.status_code == 200
    assert len(resp.json()) == 2

def test_delete_user_ok():
    main.users.clear()
    main.next_id = 1
    client.post("/users", json={"name": "张三", "age": 20})
    resp = client.delete("/users/1")
    assert resp.status_code == 200
    assert client.get("/users/1").status_code == 404

def test_delete_user_error():
    main.users.clear()
    main.next_id = 1
    client.post("/users", json={"name": "张三", "age": 20})
    resp = client.delete("/users/999")
    assert resp.status_code == 404