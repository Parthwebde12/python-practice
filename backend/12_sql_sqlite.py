"""12 - SQL & SQLite (built into Python stdlib)."""

import sqlite3

conn = sqlite3.connect(":memory:")

with conn:
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
    # Use ? placeholders to prevent SQL injection
    conn.execute("INSERT INTO users (name) VALUES (?)", ("Asha",))
    conn.execute("INSERT INTO users (name) VALUES (?)", ("Riya",))

print("Users:", list(conn.execute("SELECT * FROM users")))
conn.close()
