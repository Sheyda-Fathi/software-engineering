from datetime import date
from .errors import LoanAlreadyReturned
class Loan:
    def __init__(self, book, member):
        self.book = book
        self.member = member
        self.loan_date = date.today()
        self.return_date = None

    @property
    def is_returned(self) -> bool:
        return self.return_date is not None

    def mark_returned(self) -> None:
        if self.is_returned:
            raise LoanAlreadyReturned("This loan has already been returned")
        self.return_date = date.today()

    def __str__(self) -> str:
        status = "Returned" if self.is_returned else "Active"
        return (f"info :\n"
            f"  Loan: {self.book.title} | "
            f"  Member: {self.member.name} | "
            f"  Loan date: {self.loan_date} | "
            f"  Status: {status}")
