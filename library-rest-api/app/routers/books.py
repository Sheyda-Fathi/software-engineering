from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app import models, schemas
from app.database import get_db

router = APIRouter(prefix="/books", tags=["books"])

@router.post("", response_model=schemas.BookOut, status_code=201)
def create_book(data: schemas.BookCreate, db: Session = Depends(get_db)):
    if db.get(models.Author, data.author_id) is None:
        raise HTTPException(status_code=404, detail="Author not found")
    book = models.Book(**data.model_dump())
    db.add(book)
    db.commit()
    db.refresh(book)
    return book


@router.get("", response_model=list[schemas.BookOut])
def list_books(db: Session = Depends(get_db)):
    return db.scalars(select(models.Book).order_by(models.Book.id)).all()