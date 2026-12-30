"""12 - SQL & SQLite (built into Python stdlib — zero extra installs)."""

import sqlite3

# ":memory:" creates a temporary database in RAM
conn = sqlite3.connect(":memory:")

with conn:
    conn.execute(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL
        )
        """
    )

    # Always use ? placeholders (prevents SQL injection!)
    users = [("Asha", "Developer"), ("Riya", "Engineer"), ("Dev", "Developer")]
    conn.executemany("INSERT INTO users (name, role) VALUES (?, ?)", users)

print("=== All Users ===")
for row in conn.execute("SELECT id, name, role FROM users"):
    print(" ", row)

print("\n=== Filter by Role ===")
for row in conn.execute("SELECT name FROM users WHERE role = ?", ("Developer",)):
    print(" ", row)

with conn:
    conn.execute("UPDATE users SET role = ? WHERE name = ?", ("Senior Dev", "Asha"))

print("\n=== After Update ===")
print(" ", conn.execute("SELECT name, role FROM users WHERE name = ?", ("Asha",)).fetchone())

conn.close()
