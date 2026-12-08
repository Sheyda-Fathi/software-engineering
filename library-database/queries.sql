-- 1. SELECT and WHERE
SELECT title,copies_total
FROM books
WHERE copies_total >2;


-- 2. ORDER BY
SELECT title
FROM books
ORDER BY title ASC;

-- 3. DISTINCT
SELECT DISTINCT authors.name
FROM authors
JOIN books ON authors.id = books.author_id;

-- 4. INNER JOIN
SELECT books.title,authors.name
FROM books
JOIN authors ON authors.id = books.author_id;

-- 5. Multiple JOINs
SELECT loans.loan_date,loans.due_date,members.name,books.title
FROM loans
JOIN members ON loans.member_id=members.id
JOIN books ON loans.book_id=books.id;

-- 6. GROUP BY
SELECT COUNT(id) AS book_count ,author_id
FROM books
GROUP BY author_id;

-- 7. HAVING
SELECT author_id, COUNT(id) AS book_count
FROM books
GROUP BY author_id
HAVING COUNT(id) > 1;

-- 8. Aggregate Functions
SELECT AVG(copies_total) AS average_copies
FROM books;

-- 9. Subquery
SELECT title,copies_available
FROM books
WHERE copies_available >
    (SELECT AVG(copies_available )
    FROM books);

-- 10. NULL
SELECT id, book_id,member_id,loan_date,due_date
FROM loans
WHERE return_date IS NULL;

-- 11. LEFT JOIN
SELECT authors.name
FROM authors
LEFT JOIN books ON authors.id = books.author_id
WHERE books.id IS NULL;

-- 12. CASE
SELECT title,copies_available,
    CASE
        WHEN copies_available = 0 THEN 'no available right now'
        WHEN copies_available = 1 THEN 'only one of them is available'
        ELSE 'available'
    END AS availability_status
FROM books;

-- 13. Date Functions
SELECT id,book_id,member_id,due_date
FROM loans
WHERE due_date < '2026-12-07' AND return_date IS NULL;
