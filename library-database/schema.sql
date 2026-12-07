CREATE TABLE authors(
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE books(
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    author_id INTEGER NOT NULL,
    copies_total INTEGER NOT NULL CHECK (copies_total >=1 ) ,
    copies_available INTEGER NOT NULL CHECK (copies_available >= 0 AND copies_available <= copies_total),
    FOREIGN KEY (author_id) REFERENCES authors(id) ON DELETE RESTRICT
);

CREATE TABLE members(
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
);

CREATE TABLE loans(
    id INTEGER PRIMARY KEY,
    book_id INTEGER  NOT NULL,
    member_id INTEGER NOT NULL,
    loan_date TEXT NOT NULL,
    due_date TEXT NOT NULL,
    return_date TEXT,
    FOREIGN KEY (book_id) REFERENCES books(id) ON DELETE RESTRICT,
    FOREIGN KEY (member_id) REFERENCES members(id) ON DELETE RESTRICT,
    CHECK (due_date >=loan_date),
    CHECK (return_date IS NULL OR return_date >= loan_date)
);