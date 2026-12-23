from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException

class UserCreate(BaseModel):
    name : str
    age : int

users = {}
next_id = 1
app = FastAPI()

@app.get("/")
def root():
    return {"message" : "hello"}

@app.post("/users", status_code = 201)
def create_user(user : UserCreate):
    global next_id
    uid = next_id
    next_id += 1
    users[uid] = {"id" : uid, "name" : user.name, "age" : user.age}
    return users[uid]

@app.get("/users/{user_id}")
def get_user(user_id : int):
    user = users.get(user_id)
    if not user:
        raise HTTPException(status_code = 404, detail = "user is not found")
    return user

@app.get("/users")
def get_all_users():
    return list(users.values())

@app.delete("/users/{user_id}")
def delete_user(user_id : int):
    user = users.get(user_id)
    if user is None:
        raise HTTPException(status_code = 404, detail = "user is not found")
    del users[user_id]
    return {"message" : "删除成功"}
