from library.book import Book
from library.errors import BookNotAvailable, LoanAlreadyReturned, LoanLimitReached
from library.library import Library
from library.member import Member


def main() -> None:
    library = Library()

    math = Book("math 1", "ali ahmadi", 1)
    python = Book("python basics", "sara karimi", 3)
    algo = Book("algorithms", "reza moradi", 2)
    data = Book("data mining", "mina saberi", 2)
    for book in (math, python, algo, data):
        library.add_book(book)

    sara = Member("M1", "sara")
    ali = Member("M2", "ali")
    library.add_member(sara)
    library.add_member(ali)

    print("1.successful borrow")
    loan = library.borrow(sara, math)
    print(loan)
    print(f"available copies of {math.title}: {math.available_copies}")

    print("\n 2.book not available")
    try:
        library.borrow(ali, math)
    except BookNotAvailable as error:
        print(f"error: {error}")

    print("\n 3.loan limit reached")
    library.borrow(sara, python)
    library.borrow(sara, algo)
    try:
        library.borrow(sara, data)
    except LoanLimitReached as error:
        print(f"error: {error}")
    print(f"copies of {data.title} still available: {data.available_copies}")

    print("\n 4.return a book")
    library.return_book(loan)
    print(loan)
    print(f"available copies of {math.title}: {math.available_copies}")

    print("\n 5.return the same loan again")
    try:
        library.return_book(loan)
    except LoanAlreadyReturned as error:
        print(f"error: {error}")

    print("\n 6.search")
    for book in library.search("python"):
        print(book)

    print("\nactive loans")
    for active in library.active_loans:
        print(active)


if __name__ == "__main__":
    main()