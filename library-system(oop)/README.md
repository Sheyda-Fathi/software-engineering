# Library Management System (OOP)

A small in-memory library management model written in Python.
It focuses on  object-oriented design.
There is no database and no user interface.
all console output lives in `demo.py`.

## Features
- Add books (with a number of copies) and register members
- Borrow a book (limited to 3 active loans per member)
- Return a book
- Search books by title or author
- List all active loans
- Clear, specific errors for every broken rule

## Project Structure
```text
library-system(oop)/
├── library/
│   ├── __init__.py
│   ├── book.py
│   ├── member.py
│   ├── loan.py
│   ├── library.py
│   └── errors.py
├── design/
│   ├── class-diagram.png
│   ├── borrow-return-flow.png
│   └── output.png
│   └── complete-diagram.drawio
├── demo.py
├── README.md
└── .gitignore
```

## Classes and Responsibilities

| Class | Responsibility |
| --- | --- |
| `Book` | Stores book information and manages its own copy count (`borrow_copy`, `return_copy`). |
| `Member` | Stores member information and knows its own active loans and loan limit. |
| `Loan` | Records one borrowing: which book, which member, loan date, and return date. |
| `Library` | Coordinates everything: owns the collections of books, members, and loans, and applies the rules. |
| `LibraryError` | Base class for all library-specific errors. |
| `BookNotAvailable` | Raised when a book has no available copy. |
| `LoanLimitReached` | Raised when a member already has the maximum number of active loans. |
| `LoanAlreadyReturned` | Raised when a loan that is already returned is returned again. |

## Business Rules

| Rule | Behavior |
| --- | --- |
| Availability | Only a book with at least one available copy can be borrowed, otherwise `BookNotAvailable` is raised. |
| Loan limit | A member can have at most 3 active loans, otherwise `LoanLimitReached` is raised. |
| Returning | Returning a book increases its available copies and removes the loan from the member's active loans. |
| Double return | A loan that was already returned cannot be returned again (`LoanAlreadyReturned`). |
| Unique members | Two members cannot share the same `member_id`. |

## Design Decisions

- **Composition over inheritance.** A `Library` is not a kind of `Book` or `Member`; it has books, members, and loans. So `Library` holds collections of these objects instead of inheriting from them.
- **Each rule has one owner.** The loan limit lives only in `Member`, because a member knows its own loans. `Library` just asks `member.can_borrow()`. The copy count lives only in `Book`, so `borrow_copy()` belongs to `Book`, not to `Library`.
- **Rules are checked before any state changes.** In `Library.borrow`, the loan limit is checked first and `book.borrow_copy()` is called afterwards. If it were the other way around, a rejected borrow would still use up a copy.
- **Encapsulation.** Copy counts are stored in private attributes and exposed through read-only properties, so no outside code can set `available_copies` to an arbitrary number.
- **Custom exceptions.** The model classes only raise errors; they never print. All custom errors inherit from `LibraryError`, so callers can catch one specific error or all of them.
- **No console I/O inside the model.** There is no `print()` or `input()` in `Book`, `Member`, `Loan`, or `Library`. `demo.py` is the only place that handles errors and prints messages.
- **YAGNI.** No database, no GUI, no authentication, and no fines for now. Late fees can be added later using the loan dates already stored in `Loan`.

## Design Diagrams

![Class diagram](design/class-diagram.png)

![Borrow and return flow](design/borrow-return-flow.png)

## How to Run

Requires Python 3.9 or newer.

```bash
python demo.py
```

The demo runs these scenarios: successful borrow, unavailable book, loan limit reached, returning a book, returning the same loan twice, and searching.

## Example Output

[check here for output](design/output.png)

## What I Learned

- How to split a problem into classes with a single responsibility
- How encapsulation protects an object's state
- How custom exceptions make rules explicit
- Working with a Git feature-branch workflow