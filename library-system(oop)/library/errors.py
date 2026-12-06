class LibraryError(Exception):
    """Base class for all library errors"""


class BookNotAvailable(LibraryError):
    """No copy of the book is available"""


class LoanLimitReached(LibraryError):
    """The member has reached the maximum number of active loans"""


class LoanAlreadyReturned(LibraryError):
    """The loan has already been returned"""