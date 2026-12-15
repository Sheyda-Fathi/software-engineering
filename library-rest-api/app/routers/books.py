from fastapi import APIRouter
from app.schemas import BookCreate,Book

router=APIRouter(prefix="/books",tags=["books"])
books_db: list[Book] = []
next_id = 1

@router.get("",response_model=list[Book])
def list_books():
    return books_db

@router.post("",response_model=Book,status_code=201)
def create_book(book:BookCreate):
    global next_id
    new_book = Book(id=next_id,**book.model_dump())
    next_id+=1
    books_db.append(new_book)
    return new_book