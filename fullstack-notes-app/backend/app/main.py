from fastapi import Depends, FastAPI, HTTPException
import fastapi
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from app.auth import create_token, get_current_user, hash_password, verify_password
from app.database import Base, engine, get_db
from app.models import Note, User
from app.schemas import NoteData, NoteOut, UserCreate

Base.metadata.create_all(engine)
app = FastAPI(title="Fullstack Notes App", description="A simple notes application built with FastAPI and React", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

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

@app.post("/login")
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.username == form.username))
    if user is None or not verify_password(form.password, user.hashed_password):
        raise HTTPException(401, "Wrong username or password")
    return {"access_token": create_token(user.id), "token_type": "bearer"}

def get_own_note(note_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Note:
    note = db.get(Note, note_id)
    if note is None or note.owner_id != user.id:
        raise HTTPException(404, "Note not found")
    return note


@app.get("/notes", response_model=list[NoteOut])
def list_notes(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.scalars(select(Note).where(Note.owner_id == user.id)).all()


@app.post("/notes", response_model=NoteOut, status_code=201)
def create_note(data: NoteData, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    note = Note(title=data.title, content=data.content, owner_id=user.id)
    db.add(note)
    db.commit()
    db.refresh(note)
    return note


@app.put("/notes/{note_id}", response_model=NoteOut)
def update_note(data: NoteData, note: Note = Depends(get_own_note), db: Session = Depends(get_db)):
    note.title = data.title
    note.content = data.content
    db.commit()
    db.refresh(note)
    return note


@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note: Note = Depends(get_own_note), db: Session = Depends(get_db)):
    db.delete(note)
    db.commit()