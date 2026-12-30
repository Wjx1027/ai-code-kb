from fastapi import FastAPI, Depends
from pydantic import BaseModel
from fastapi import HTTPException
from sqlalchemy.orm import Session
from database import engine, SessionLocal, Base
from models import User

Base.metadata.create_all(bind=engine)

class UserCreate(BaseModel):
    name : str
    age : int

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

app = FastAPI()

@app.get("/")
def root():
    return {"message" : "hello"}

@app.post("/users", status_code = 201)
def create_user(user : UserCreate, db: Session = Depends(get_db)):
    u = User(name = user.name, age = user.age)
    db.add(u)
    db.commit()
    db.refresh(u)
    return {"id" : u.id, "name" : u.name, "age" : u.age}
    

@app.get("/users/{user_id}")
def get_user(user_id : int, db: Session = Depends(get_db)):
    u = db.get(User, user_id)
    if not u:
        raise HTTPException(status_code = 404, detail = "user is not found")
    return {"id" : u.id, "name" : u.name, "age" : u.age}

@app.get("/users")
def get_all_users(db: Session = Depends(get_db)):
    rows = db.query(User).all()
    return [{"id" : u.id, "name" : u.name, "age" : u.age} for u in rows]

@app.delete("/users/{user_id}")
def delete_user(user_id : int, db: Session = Depends(get_db)):
    u = db.get(User, user_id)
    if u is None:
        raise HTTPException(status_code = 404, detail = "user is not found")
    db.delete(u)
    db.commit()
    return {"message" : "删除成功"}
