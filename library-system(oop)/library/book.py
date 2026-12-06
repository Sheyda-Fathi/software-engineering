from .errors import BookNotAvailable

class Book():
    def __init__(self, title: str, author: str, copies: int = 1):
        if not title.strip():
            raise ValueError("title must not be empty")
        if isinstance(copies, bool) or not isinstance(copies, int) or copies < 1:
            raise ValueError("copies must be a positive integer")
        self.title = title
        self.author = author
        self._total_copies = copies
        self._available = copies

    @property
    def total_copies(self) -> int :
        return self._total_copies

    @property
    def available_copies(self) -> int :
        return self._available

    def is_available(self) -> bool :
        # if self._available ==0 :
        #     raise BookNotAvailable(f"{self.title} has't any available copy")
        return self._available > 0

    def borrow_copy(self) -> None :
        if not self.is_available() :
            raise BookNotAvailable(f"{self.title}  has no available copy")
        self._available -=1

    def return_copy(self) -> None:
        if self._available >= self._total_copies:
            raise ValueError("all copies are already returned")
        self._available += 1

    def __str__(self):
        return f'this is {self.title} , written by {self.author}'