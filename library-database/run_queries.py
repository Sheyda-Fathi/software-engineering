import sqlite3
from datetime import date, timedelta
from pathlib import Path
DB_NAME = Path(__file__).parent / "library.db"

def get_connection():
    conn=sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def get_member_loans(member_id):
    conn=get_connection()
    try:
        cursor=conn.cursor()
        query = """
            SELECT loans.id, books.title, loans.loan_date, loans.due_date
            FROM loans
            JOIN books ON loans.book_id = books.id
            WHERE loans.member_id = ? AND loans.return_date IS NULL
        """
        cursor.execute(query,(member_id,))
        results = cursor.fetchall()
        if not results :
            print(f"member {member_id} has no active loans")
            return []
        print(f"active loans for member {member_id}:\n")
        for row in results:
            print(f"  loan id: {row[0]} | title: {row[1]} | loan date: {row[2]} | due date: {row[3]}")
        return results
    except sqlite3.Error as e:
        print(f"database error:{e}")
        return []
    finally:
        conn.close()

def borrow_book(member_id,book_id):
    today=date.today()
    due_date =today+timedelta(days=14)
    conn = get_connection()
    try:
        with conn :
            cursor = conn.cursor()
            cursor.execute("SELECT id FROM members WHERE id = ? ", (member_id,))
            if not cursor.fetchone():
                print(f"error:member {member_id} not found")
                return
            
            cursor.execute("SELECT copies_available FROM books WHERE id = ?", (book_id,))
            book = cursor.fetchone()
            if not book:
                print(f"error:book {book_id} not found")
                return
            copies_available = book[0]
            
            cursor.execute("SELECT COUNT(*) FROM loans WHERE member_id = ? AND return_date IS NULL", (member_id,))
            active_loans = cursor.fetchone()[0]
            
            if active_loans >= 3:
                print(f"error:member {member_id} has reached the limit of 3 active loans")
                return
            
            if copies_available <= 0:
                print(f"error:book {book_id} has no available copies")
                return
            
            cursor.execute("""INSERT INTO loans (book_id, member_id, loan_date, due_date, return_date) VALUES (?,?,?,?,NULL)""",(book_id,member_id,today.isoformat(),due_date.isoformat()))

            cursor.execute("""
                UPDATE books
                SET copies_available = copies_available - 1
                WHERE id = ? AND copies_available > 0
            """, (book_id,))

            if cursor.rowcount == 0:
                raise sqlite3.IntegrityError("book is no longer available")
            print(f"success:member {member_id} borrowed book {book_id}")
            
    except sqlite3.Error as e:
       print(f"transaction failed: {e}")
    finally:
        conn.close()

def return_book(loan_id):
    today = date.today()
    conn = get_connection()
    
    try:
        with conn:
            cursor = conn.cursor()
            cursor.execute("SELECT book_id, return_date FROM loans WHERE id = ?",(loan_id,))
            loan = cursor.fetchone()
            
            if not loan:
                print(f"error:loan {loan_id} not found")
                return
            book_id, return_date = loan
            
            if return_date is not None:
                print(f"error:loan {loan_id} has already been returned")
                return

            cursor.execute("UPDATE loans SET return_date = ? WHERE id = ?",(today.isoformat(), loan_id))

            cursor.execute("""
                UPDATE books
                SET copies_available = copies_available + 1
                WHERE id = ? AND copies_available < copies_total
            """, (book_id,))

            if cursor.rowcount == 0:
                raise sqlite3.IntegrityError("book inventory is already at its maximum")
            print(f"success:loan {loan_id} returned")
                    
    except sqlite3.Error as e:
        print(f"transaction failed: {e}")
    finally:
        conn.close()


if __name__=="__main__":
    print("test1 : \n")
    get_member_loans(1)
    print("------------------------------------")
    print("test2 : \n")
    get_member_loans("' OR 1=1 --")
    print("------------------------------------")
    print("test3 : \n")
    borrow_book(1,4)
    print("------------------------------------")
    print("test4 : \n")
    return_book(1)