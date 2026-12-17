from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app import models, schemas
from app.auth import get_current_user
from app.database import get_db

router = APIRouter(prefix="/authors", tags=["authors"])


@router.post(
    "",
    response_model=schemas.AuthorOut,
    status_code=201,
    dependencies=[Depends(get_current_user)],
)
def create_author(data: schemas.AuthorCreate, db: Session = Depends(get_db)):
    exists = db.scalar(select(models.Author).where(models.Author.name == data.name))
    if exists is not None:
        raise HTTPException(status_code=409, detail="Author already exists")
    author = models.Author(name=data.name)
    db.add(author)
    db.commit()
    db.refresh(author)
    return author


@router.get("", response_model=list[schemas.AuthorOut])
def list_authors(db: Session = Depends(get_db)):
    return db.scalars(select(models.Author).order_by(models.Author.id)).all()


@router.get("/{author_id}", response_model=schemas.AuthorOut)
def get_author(author_id: int, db: Session = Depends(get_db)):
    author = db.get(models.Author, author_id)
    if author is None:
        raise HTTPException(status_code=404, detail="Author not found")
    return author


@router.put(
    "/{author_id}",
    response_model=schemas.AuthorOut,
    dependencies=[Depends(get_current_user)],
)
def update_author(author_id: int, data: schemas.AuthorCreate, db: Session = Depends(get_db)):
    author = db.get(models.Author, author_id)
    if author is None:
        raise HTTPException(status_code=404, detail="Author not found")

    same_name = db.scalar(
        select(models.Author).where(
            models.Author.name == data.name, models.Author.id != author_id
        )
    )
    if same_name is not None:
        raise HTTPException(status_code=409, detail="Author already exists")
    author.name = data.name
    db.commit()
    db.refresh(author)
    return author


@router.delete(
    "/{author_id}",
    status_code=204,
    dependencies=[Depends(get_current_user)],
)
def delete_author(author_id: int, db: Session = Depends(get_db)):
    author = db.get(models.Author, author_id)
    if author is None:
        raise HTTPException(status_code=404, detail="Author not found")
    if author.books:
        raise HTTPException(status_code=409, detail="Author still has books")
    db.delete(author)
    db.commit()