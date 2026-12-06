from .book import Book
from .errors import LoanLimitReached
from .loan import Loan
from .member import Member

class Library:
    def __init__(self):
        self._books: list[Book]= []
        self._members: list[Member] = []
        self._loans: list[Loan] = []

    @property
    def active_loans(self) -> list[Loan]:
        return [loan for loan in self._loans if not loan.is_returned]

    def add_book(self,book:Book) -> None:
        if book in self._book:
            raise ValueError('this book is already in the library')
        self._books.append(book)

    def add_member(self,member:Member) -> None:
        if any(m.member.id == member.member_id for m in  self._members):
            raise ValueError(f"member id {member.member_id} already exists")
        self._members.append(member)
        