import sqlite3
import requests

URL = "https://restmancer.vercel.app/api/books"

def fetch_books(limit=5):
    params = {"fields": "title,author,publishedYear", "limit": limit}
    r = requests.get(URL, params=params, timeout=10)
    r.raise_for_status()
    data = r.json()
    return data["data"]

def create_table(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS books (
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            year INTEGER,
            UNIQUE(title, author)
        )
    """)

def save_books(conn, books):
    for book in books:
        conn.execute(
            "INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)",
            (book["title"], book["author"], book.get("publishedYear")),
        )
    conn.commit()

def show_books(conn):
    for title, author, year in conn.execute("SELECT title, author, year FROM books"):
        print(title, "|", author, "|", year)

if __name__ == "__main__":
    try:
        books = fetch_books()
        conn = sqlite3.connect("books.db")
        create_table(conn)
        save_books(conn, books)
        show_books(conn)
        conn.close()
    except requests.RequestException as e:
        print("Could not fetch books from the API:", e)