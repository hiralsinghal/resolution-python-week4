import sqlite3

conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               title TEXT NOT NULL,
               author TEXT NOT NULL,
               read INTEGER DEFAULT 0
    )
""")
conn.commit()

cursor.execute(
    "INSERT INTO books (title, author) VALUES (?, ?)",
    ("Mistborn", "Brandon Sanderson")
)
conn.commit()