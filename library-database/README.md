# Library Database Management System
A relational database project built with **SQLite and Python** to manage a library's books, authors, members, and borrowing activities.
This project is part of my Software Engineering learning roadmap and focuses on relational database design, SQL queries, database constraints, indexing, and safe database operations using Python's built-in `sqlite3` module.

## Project Overview
The Library Database Management System provides a structured way to manage library operations, including:

- Storing books and their authors
- Managing library members
- Tracking book loans and returns
- Monitoring available book copies
- Enforcing borrowing rules and data integrity
The project uses raw SQL and Python's standard `sqlite3` library without an ORM or external database framework.

## Technologies
- **Python**
- **SQLite**
- **SQL**
- **Git & GitHub**

## Project Structure
```text
library-database/
├── schema.sql
├── seed.sql
├── queries.sql
├── indexes.sql
├── run_queries.py
├── library-database-er-diagram.png
└── README.md
```
The SQLite database file (`library.db`) is generated locally and is not included in version control.

## Database Design
The database consists of four main tables:

| Table | Description |
|---|---|
| `authors` | Stores author information |
| `books` | Stores book details and copy availability |
| `members` | Stores library member information |
| `loans` | Tracks borrowing and returning activities |

### Entity Relationships
- One author can write multiple books.
- One book can have multiple loan records.
- One member can have multiple loan records.
- Each loan belongs to one book and one member.

### ER Diagram
![Library Database ER Diagram](library-database-er-diagram.png)

## Database Constraints
The schema enforces data integrity through:
- **PRIMARY KEY** constraints for entity identification.
- **FOREIGN KEY** constraints to maintain valid relationships.
- **UNIQUE** constraint on member email addresses.
- **NOT NULL** constraints on required fields.
- **CHECK** constraints to validate book copy counts and loan dates.
- **ON DELETE RESTRICT** to prevent deleting authors, books, or members that are referenced by existing records.

Foreign key enforcement is enabled for every database connection using:

```sql
PRAGMA foreign_keys = ON;
```

## Sample Data
The database includes sample records for:
| Table | Number of Records |
|---|---:|
| Authors | 6 |
| Books | 8 |
| Members | 5 |
| Loans | 9 |

The sample data includes both active and returned loans.

## SQL Queries
The `queries.sql` file contains 13 SQL queries demonstrating:
1. SELECT and WHERE
2. ORDER BY
3. DISTINCT
4. INNER JOIN
5. Multiple JOIN operations
6. GROUP BY
7. HAVING
8. Aggregate functions (AVG)
9. Subqueries
10. NULL handling
11. LEFT JOIN
12. CASE expressions
13. Filtering overdue active loans

## Database Indexing
The project includes three indexes to improve query performance:

```sql
CREATE INDEX idx_books_author_id ON books(author_id);
CREATE INDEX idx_loans_member_id ON loans(member_id);
CREATE INDEX idx_loans_book_id ON loans(book_id);
```
Query performance was inspected using SQLite's `EXPLAIN QUERY PLAN`.
For the member-loan lookup, the query plan changed from a full table scan:
```text
SCAN loans
```

to an indexed search:
```text
SEARCH loans USING INDEX idx_loans_member_id (member_id=?)
```

This confirms that SQLite can use the index for the selected lookup.

## Python Database Operations
The `run_queries.py` file implements database operations using Python's built-in `sqlite3` module.
Implemented functions:
- `get_connection()` – Creates a database connection and enables foreign key enforcement.
- `get_member_loans(member_id)` – Retrieves a member's active loans.
- `borrow_book(member_id, book_id)` – Registers a new loan.
- `return_book(loan_id)` – Registers a book return.

### Business Rules
- A member can have a maximum of **3 active loans**.
- A book cannot be borrowed if no copies are available.
- Borrowing a book creates a loan record and decreases its available copy count.
- Returning a book updates the loan's return date and increases its available copy count.
- The default borrowing period is **14 days**.

### Transaction Management
Borrowing and returning operations use SQLite transaction management through Python's connection context manager.
If a database operation fails, the transaction is rolled back to prevent partial updates.

### SQL Injection Prevention
All user-supplied values are passed through parameterized queries using `?` placeholders.
Example:
```python
cursor.execute(
    "SELECT id FROM members WHERE id = ?",
    (member_id,)
)
```
This prevents user input from being interpreted as executable SQL.

## Testing and Validation
The project was manually tested to verify database constraints and Python business rules.
| Test | Expected Result | Status |
|---|---|---|
| Duplicate member email | UNIQUE constraint violation | Passed |
| Invalid total book copies | CHECK constraint violation | Passed |
| Available copies greater than total copies | CHECK constraint violation | Passed |
| Non-existent author reference | FOREIGN KEY constraint violation | Passed |
| Deleting an author with existing books | RESTRICT deletion | Passed |
| Invalid return date | CHECK constraint violation | Passed |
| Borrowing within the allowed limit | Successful loan | Passed |
| Borrowing beyond the 3-loan limit | Operation rejected | Passed |
| SQL injection input | No unauthorized records returned | Passed |
| Successful book return | Loan and inventory updated | Passed |

## How to Run
### 1. Clone the repository
```bash
git clone https://github.com/Sheyda-Fathi/software-engineering.git
```

### 2. Navigate to the project directory
```bash
cd software-engineering/library-database
```

### 3. Create the database schema
```bash
python -c "import sqlite3; c=sqlite3.connect('library.db'); c.executescript(open('schema.sql', encoding='utf-8').read()); c.close()"
```

### 4. Insert sample data
```bash
python -c "import sqlite3; c=sqlite3.connect('library.db'); c.execute('PRAGMA foreign_keys=ON'); c.executescript(open('seed.sql', encoding='utf-8').read()); c.commit(); c.close()"
```

### 5. Create indexes
```bash
python -c "import sqlite3; c=sqlite3.connect('library.db'); c.executescript(open('indexes.sql', encoding='utf-8').read()); c.commit(); c.close()"
```

### 6. Run Python operations
```bash
python run_queries.py
```
**Note:** Run the schema, seed, and index commands only when initializing a fresh database. Running the initialization commands repeatedly may cause duplicate table or record errors.

## What I Learned
Through this project, I practiced:
- Designing relational database schemas.
- Understanding primary keys and foreign keys.
- Writing SQL queries using joins, subqueries, and aggregate functions.
- Applying database constraints to protect data integrity.
- Improving query performance with indexes.
- Using `EXPLAIN QUERY PLAN` to inspect query execution.
- Connecting Python applications to SQLite.
- Implementing parameterized queries to prevent SQL injection.
- Managing transactions and maintaining consistency across related updates.
---

**Project:** Library Database Management System
**Part of:** Software Engineering Roadmap
**Repository:** [Sheyda-Fathi/software-engineering](https://github.com/Sheyda-Fathi/software-engineering)