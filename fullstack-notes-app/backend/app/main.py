from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.auth import hash_password
from app.database import Base, engine, get_db
from app.models import User
from app.schemas import UserCreate

Base.metadata.create_all(engine)
app = FastAPI(title="Fullstack Notes App", description="A simple notes application built with FastAPI and React", version="1.0.0")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/register", status_code=201)
def register(data: UserCreate, db: Session = Depends(get_db)):
    if db.scalar(select(User).where(User.username == data.username)):
        raise HTTPException(409, "Username already taken")
    db.add(User(username=data.username, hashed_password=hash_password(data.password)))
    db.commit()
    return {"message": "registered"}