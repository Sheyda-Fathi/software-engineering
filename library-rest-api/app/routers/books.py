from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app import models, schemas
from app.auth import get_current_user
from app.database import get_db

router = APIRouter(prefix="/books", tags=["books"])


@router.post(
    "",
    response_model=schemas.BookOut,
    status_code=201,
    dependencies=[Depends(get_current_user)],
)
def create_book(data: schemas.BookCreate, db: Session = Depends(get_db)):
    if db.get(models.Author, data.author_id) is None:
        raise HTTPException(status_code=404, detail="Author not found")
    book = models.Book(**data.model_dump())
    db.add(book)
    db.commit()
    db.refresh(book)
    return book


@router.get("", response_model=list[schemas.BookOut])
def list_books(q: str | None = None, db: Session = Depends(get_db)):
    stmt = select(models.Book).order_by(models.Book.id)
    if q:
        stmt = stmt.where(models.Book.title.ilike(f"%{q}%"))
    return db.scalars(stmt).all()


@router.get("/{book_id}", response_model=schemas.BookOut)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.get(models.Book, book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.put(
    "/{book_id}",
    response_model=schemas.BookOut,
    dependencies=[Depends(get_current_user)],
)
def update_book(book_id: int, data: schemas.BookCreate, db: Session = Depends(get_db)):
    book = db.get(models.Book, book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    if db.get(models.Author, data.author_id) is None:
        raise HTTPException(status_code=404, detail="Author not found")
    active_loans = len([loan for loan in book.loans if loan.returned_at is None])
    if data.copies < active_loans:
        raise HTTPException(status_code=409, detail="Copies cannot be less than active loans")
    book.title = data.title
    book.author_id = data.author_id
    book.copies = data.copies
    db.commit()
    db.refresh(book)
    return book


@router.delete(
    "/{book_id}",
    status_code=204,
    dependencies=[Depends(get_current_user)],
)
def delete_book(book_id: int, db: Session = Depends(get_db)):
    book = db.get(models.Book, book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    if book.loans:
        raise HTTPException(status_code=409, detail="Book has loan history")
    db.delete(book)
    db.commit()