from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app import models, schemas
from app.database import get_db

router = APIRouter(prefix="/authors", tags=["authors"])

@router.post("", response_model=schemas.AuthorOut, status_code=201)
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