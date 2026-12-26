import csv
import re
import sqlite3
from pathlib import Path

CSV_FILE = Path(__file__).parent / "users.csv"
DB_FILE = Path(__file__).parent / "users.db"

def read_users():
    with open(CSV_FILE, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def clean_user(row):
    name = (row["name"] or "").strip()
    email = (row["email"] or "").strip().lower()
    if not name:
        return None
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return None
    return name, email

def create_table(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)

def save_users(conn, rows):
    inserted = 0
    duplicates = 0
    invalid = 0
    for row in rows:
        user = clean_user(row)
        if user is None:
            invalid += 1
            continue
        cur = conn.execute("INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)", user)
        if cur.rowcount == 1:
            inserted += 1
        else:
            duplicates += 1
    conn.commit()
    return inserted, duplicates, invalid

if __name__ == "__main__":
    conn = sqlite3.connect(DB_FILE)
    create_table(conn)
    inserted, duplicates, invalid = save_users(conn, read_users())
    print("Inserted:", inserted)
    print("Duplicates skipped:", duplicates)
    print("Invalid skipped:", invalid)
    conn.close()