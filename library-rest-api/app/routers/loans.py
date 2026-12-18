from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from app import models, schemas
from app.auth import get_current_user
from app.database import get_db

router = APIRouter(prefix="/loans", tags=["loans"])

@router.post("", response_model=schemas.LoanOut, status_code=201)
def borrow_book(data: schemas.LoanCreate,db: Session = Depends(get_db),current_user: models.User = Depends(get_current_user),):
    book = db.get(models.Book, data.book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")

    active = [loan for loan in book.loans if loan.returned_at is None]
    if len(active) >= book.copies:
        raise HTTPException(status_code=409, detail="No copies available")
    if any(loan.user_id == current_user.id for loan in active):
        raise HTTPException(status_code=409, detail="You already borrowed this book")
    loan = models.Loan(user_id=current_user.id, book_id=book.id)
    db.add(loan)
    db.commit()
    db.refresh(loan)
    return loan


@router.post("/{loan_id}/return", response_model=schemas.LoanOut)
def return_book(loan_id: int,db: Session = Depends(get_db),current_user: models.User = Depends(get_current_user),):
    loan = db.get(models.Loan, loan_id)
    if loan is None:
        raise HTTPException(status_code=404, detail="Loan not found")
    if loan.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="This loan belongs to another user")
    if loan.returned_at is not None:
        raise HTTPException(status_code=409, detail="Loan already returned")
    loan.returned_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(loan)
    return loan


@router.get("/me", response_model=list[schemas.LoanOut])
def my_loans(only_active: bool = False,db: Session = Depends(get_db),current_user: models.User = Depends(get_current_user),):
    stmt = (
        select(models.Loan)
        .where(models.Loan.user_id == current_user.id)
        .order_by(models.Loan.id))
    if only_active:
        stmt = stmt.where(models.Loan.returned_at.is_(None))
    return db.scalars(stmt).all()