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
        if book in self._books:
            raise ValueError('this book is already in the library')
        self._books.append(book)

    def add_member(self,member:Member) -> None:
        if any(m.member_id == member.member_id for m in  self._members):
            raise ValueError(f"member id {member.member_id} already exists")
        self._members.append(member)

    def borrow(self,member:Member , book:Book) -> Loan:
        if member not in self._members:
            raise ValueError('member is not registered yet')
        if book not in self._books:
            raise ValueError("book is not in library")
        if not member.can_borrow():
            raise LoanLimitReached(f"{member.name} has reached the loan limit")
        book.borrow_copy()
        loan = Loan(book,member)
        member.add_loan(loan)
        self._loans.append(loan)
        return loan

    def return_book(self,loan:Loan) ->None :
        if loan not in self._loans:
            raise ValueError("this loan does not belong to this library")
        loan.mark_returned()
        loan.book.return_copy()
        loan.member.remove_loan(loan)

    def search(self,query:str) -> list[Book] :
        query = query.strip().lower()
        if not query:
            raise ValueError('search query can not be empty')
        return [ book for book in self._books if query in book.title.lower() or query in book.author.lower()]