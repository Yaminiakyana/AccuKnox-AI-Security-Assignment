import sqlite3
from contextlib import closing
import requests
from pathlib import Path

response = requests.get(
    "https://openlibrary.org/search.json",
    params={
        "q": "python programming",
        "limit": 10,
        "fields": "key,title,author_name,first_publish_year",
    },
    timeout=15,
)
response.raise_for_status()
data = response.json()

print(f"Received {len(data['docs'])} results")
rows = []

for book in data["docs"]:
    work_key = book.get("key")
    title = book.get("title")
    if not work_key or not title:
        continue

    authors = book.get("author_name") or []
    author_text = ", ".join(authors) or None
    year = book.get("first_publish_year")

    rows.append((work_key, title, author_text, year))

db_path = Path(__file__).with_name("books.db")
with closing(sqlite3.connect(db_path)) as db:
    db.execute("""
        CREATE TABLE IF NOT EXISTS books (
            work_key TEXT PRIMARY KEY NOT NULL,
            title TEXT NOT NULL,
            author TEXT,
            publication_year INTEGER
        )
    """)
    db.executemany("""
        INSERT INTO books (work_key, title, author, publication_year)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(work_key) DO NOTHING
    """, rows)
    db.commit()

    saved_books = db.execute("""
        SELECT title, author, publication_year
        FROM books
        ORDER BY title
    """).fetchall()

    for title, author, year in saved_books:
        print(title, "|", author or "Unknown author", "|",
              year if year is not None else "Unknown year")
    
    total = db.execute("SELECT COUNT(*) FROM books").fetchone()[0]
    print("Total books in SQLite:", total)