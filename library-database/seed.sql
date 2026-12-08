
PRAGMA foreign_keys=ON;

-- Authors
INSERT INTO authors (id, name) VALUES
(1, 'Robert C. Martin'),
(2, 'Eric Matthes'),
(3, 'Abraham Silberschatz'),
(4, 'Thomas H. Cormen'),
(5, 'Ian Goodfellow'),
(6, 'Martin Fowler');

-- Books
INSERT INTO books
(id, title, author_id, copies_total, copies_available)
VALUES
(1, 'Clean Code', 1, 4, 2),
(2, 'Python Crash Course', 2, 3, 2),
(3, 'Database System Concepts', 3, 2, 1),
(4, 'Introduction to Algorithms', 4, 5, 5),
(5, 'Deep Learning', 5, 3, 2),
(6, 'Design Patterns', 1, 2, 2),
(7, 'SQL Cookbook', 3, 4, 3),
(8, 'The Pragmatic Programmer', 1, 3, 3);

-- Members
INSERT INTO members (id, name, email) VALUES
(1, 'Alice Johnson', 'alice@example.com'),
(2, 'Bob Smith', 'bob@example.com'),
(3, 'Charlie Brown', 'charlie@example.com'),
(4, 'Diana Miller', 'diana@example.com'),
(5, 'Ethan Wilson', 'ethan@example.com');

-- Loans
INSERT INTO loans
(id, book_id, member_id, loan_date, due_date, return_date)
VALUES
(1, 1, 1, '2026-11-20', '2026-12-20', NULL),
(2, 1, 2, '2026-11-25', '2026-12-25', NULL),
(3, 1, 3, '2026-10-01', '2026-10-15', '2026-10-12'),
(4, 2, 1, '2026-12-01', '2026-12-15', NULL),
(5, 3, 4, '2026-12-02', '2026-12-16', NULL),
(6, 7, 5, '2026-12-03', '2026-12-17', NULL),
(7, 4, 2, '2026-09-01', '2026-09-15', '2026-09-10'),
(8, 2, 3, '2026-10-05', '2026-10-19', '2026-10-18'),
(9, 5, 5, '2026-11-10', '2026-11-24', NULL);