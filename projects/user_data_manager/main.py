"""Simple User-Data Manager (stdlib only: json, csv, pathlib).

Features:
1. Add a user (name, age, email) and save to users.json
2. Read and display saved users from users.json
3. Export user records to users.csv
4. Handle missing/corrupted files cleanly with exceptions
"""

import csv
import json
from pathlib import Path

BASE_DIR = Path(__file__).parent
JSON_FILE = BASE_DIR / "users.json"
CSV_FILE = BASE_DIR / "users.csv"


def load_users() -> list[dict]:
    """Read users from users.json; return an empty list if file is missing."""
    try:
        with open(JSON_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"[info] {JSON_FILE.name} not found yet. Starting with an empty list.")
        return []
    except json.JSONDecodeError:
        print(f"[warning] {JSON_FILE.name} is empty or invalid JSON. Starting fresh.")
        return []


def save_users(users: list[dict]) -> None:
    """Save users list to users.json."""
    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=2)
    print(f"Saved {len(users)} user(s) to {JSON_FILE.name}.")


def add_user() -> None:
    """Prompt for name, age, email and append to users.json."""
    name = input("Enter name: ").strip()
    email = input("Enter email: ").strip()

    try:
        age = int(input("Enter age: ").strip())
        if age <= 0:
            raise ValueError("Age must be a positive number.")
    except ValueError as err:
        print(f"[error] Invalid age: {err}")
        return

    if not name or "@" not in email:
        print("[error] Please enter a valid name and email.")
        return

    users = load_users()
    users.append({"name": name, "age": age, "email": email})
    save_users(users)


def display_users() -> None:
    """Read and print all saved users."""
    users = load_users()
    if not users:
        print("No users saved yet.")
        return

    print("\n=== Saved Users ===")
    for i, user in enumerate(users, start=1):
        print(f"  {i}. {user['name']} | Age: {user['age']} | Email: {user['email']}")


def export_to_csv() -> None:
    """Export user records from users.json to users.csv."""
    try:
        with open(JSON_FILE, "r", encoding="utf-8") as f:
            users = json.load(f)
    except FileNotFoundError:
        print(f"[error] Cannot export: {JSON_FILE.name} does not exist yet.")
        return

    if not users:
        print("[info] No users to export.")
        return

    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "age", "email"])
        writer.writeheader()
        writer.writerows(users)

    print(f"Exported {len(users)} user(s) to {CSV_FILE.name}.")


def main() -> None:
    while True:
        print("\n--- User-Data Manager ---")
        print("1. Add user")
        print("2. Display users")
        print("3. Export to CSV")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_user()
        elif choice == "2":
            display_users()
        elif choice == "3":
            export_to_csv()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-4.")


if __name__ == "__main__":
    main()
