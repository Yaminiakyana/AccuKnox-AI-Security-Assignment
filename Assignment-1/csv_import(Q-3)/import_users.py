import csv
from pathlib import Path
import re
import sqlite3
from contextlib import closing

csv_path = Path(__file__).with_name("users.csv")

valid_users = []
email_pattern = re.compile(r"[^@\s]+@[^@\s.]+(?:\.[^@\s.]+)+")

with csv_path.open(encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    if not {"name", "email"}.issubset(reader.fieldnames or []):
        raise ValueError("The CSV must have name and email columns.")

    for row in reader:
        name = (row["name"] or "").strip()
        email = (row["email"] or "").strip().lower()

        if not name or not email_pattern.fullmatch(email):
            print(f"Skipping line {reader.line_num}: missing name or invalid email")
            continue

        valid_users.append((name, email))
        
db_path = Path(__file__).with_name("users.db")

with closing(sqlite3.connect(db_path)) as db:
    db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)
    result = db.executemany("""
        INSERT INTO users (name, email)
        VALUES (?, ?)
        ON CONFLICT(email) DO NOTHING
    """, valid_users)
    db.commit()

    print(f"Inserted {result.rowcount} new users.")

    for name, email in db.execute("SELECT name, email FROM users ORDER BY id"):
        print(name, "|", email)