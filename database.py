import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "library.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def create_tables():
    try:
        with get_connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS members (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE
                )
            """)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL,
                    member_id INTEGER,
                    FOREIGN KEY (member_id) REFERENCES members (id)
                )
            """)
    except sqlite3.Error as e:
        print("Database error:", e)


def add_member(name, email):
    if not name.strip() or not email.strip():
        print("Error: Name and email cannot be empty.")
        return False
    if "@" not in email:
        print("Error: Invalid email address.")
        return False

    try:
        with get_connection() as conn:
            conn.execute(
                "INSERT INTO members (name, email) VALUES (?, ?)",
                (name.strip(), email.strip()),
            )
            return True
    except sqlite3.IntegrityError:
        print("Error: That email is already registered.")
        return False
    except sqlite3.Error as e:
        print("Database error:", e)
        return False


def get_all_members():
    try:
        with get_connection() as conn:
            cur = conn.execute("SELECT id, name, email FROM members")
            return cur.fetchall()
    except sqlite3.Error as e:
        print("Database error:", e)
        return []


def get_member_by_id(member_id):
    try:
        with get_connection() as conn:
            cur = conn.execute(
                "SELECT id, name, email FROM members WHERE id = ?", (member_id,)
            )
            return cur.fetchone()
    except sqlite3.Error as e:
        print("Database error:", e)
        return None


def add_book(title, author, member_id=None):
    if not title.strip() or not author.strip():
        print("Error: Book title and author cannot be empty.")
        return False

    try:
        with get_connection() as conn:
            conn.execute(
                "INSERT INTO books (title, author, member_id) VALUES (?, ?, ?)",
                (title.strip(), author.strip(), member_id),
            )
            return True
    except sqlite3.IntegrityError:
        print("Error: That member ID does not exist.")
        return False
    except sqlite3.Error as e:
        print("Database error:", e)
        return False


def get_all_books():
    try:
        with get_connection() as conn:
            cur = conn.execute("SELECT id, title, author, member_id FROM books")
            return cur.fetchall()
    except sqlite3.Error as e:
        print("Database error:", e)
        return []


def get_books_by_member(member_id):
    try:
        with get_connection() as conn:
            cur = conn.execute(
                "SELECT id, title, author FROM books WHERE member_id = ?", (member_id,)
            )
            return cur.fetchall()
    except sqlite3.Error as e:
        print("Database error:", e)
        return []


def borrow_book(book_id, member_id):
    try:
        with get_connection() as conn:
            cur = conn.execute("SELECT member_id FROM books WHERE id = ?", (book_id,))
            book = cur.fetchone()
            if not book:
                print("Error: Book ID does not exist.")
                return False
            if book[0] is not None:
                print(f"Error: Book is already borrowed by Member ID {book[0]}.")
                return False

            conn.execute(
                "UPDATE books SET member_id = ? WHERE id = ?",
                (member_id, book_id),
            )
            return True
    except sqlite3.IntegrityError:
        print("Error: That Member ID does not exist.")
        return False
    except sqlite3.Error as e:
        print("Database error:", e)
        return False


def return_book(book_id):
    try:
        with get_connection() as conn:
            cur = conn.execute("SELECT member_id FROM books WHERE id = ?", (book_id,))
            book = cur.fetchone()
            if not book:
                print("Error: Book ID does not exist.")
                return False
            if book[0] is None:
                print("Error: This book is already in the library (not borrowed).")
                return False

            conn.execute("UPDATE books SET member_id = NULL WHERE id = ?", (book_id,))
            return True
    except sqlite3.Error as e:
        print("Database error:", e)
        return False


def delete_book(book_id):
    try:
        with get_connection() as conn:
            cur = conn.execute(
                "SELECT member_id FROM books WHERE id = ?",
                (book_id,)
            )
            book = cur.fetchone()
            if book is None:
                print("Error: Book ID does not exist.")
                return False

            if book[0] is not None:
                print(f"Error: Cannot delete book because it is borrowed by Member ID {book[0]}.")
                return False

            conn.execute(
                "DELETE FROM books WHERE id = ?",
                (book_id,)
            )
            return True

    except sqlite3.Error as e:
        print("Database error:", e)
        return False


def delete_member(member_id):
    try:
        with get_connection() as conn:
            cur = conn.execute(
                "SELECT COUNT(*) FROM books WHERE member_id = ?", (member_id,)
            )
            if cur.fetchone()[0] > 0:
                print("Error: Cannot delete member because they still have books.")
                return False

            cur = conn.execute("DELETE FROM members WHERE id = ?", (member_id,))
            return cur.rowcount > 0
    except sqlite3.Error as e:
        print("Database error:", e)
        return False