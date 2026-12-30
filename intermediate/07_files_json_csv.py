"""07 - File Handling, JSON & CSV (using pathlib and `with` for safety)."""

import csv
import json
from pathlib import Path

out = Path(__file__).parent / "_sample_output"
out.mkdir(exist_ok=True)

print("=== 1. Text File ===")
txt = out / "note.txt"
txt.write_text("Line 1: Hello Python!\nLine 2: Always use utf-8.\n", encoding="utf-8")
print(txt.read_text(encoding="utf-8").strip())

print("\n=== 2. JSON (API / config format) ===")
user = {"name": "Asha", "role": "dev", "skills": ["python", "sql"]}
js = out / "user.json"
with open(js, "w", encoding="utf-8") as f:
    json.dump(user, f, indent=2)
with open(js, "r", encoding="utf-8") as f:
    loaded = json.load(f)
print("  Loaded JSON:", loaded)

print("\n=== 3. CSV (table / spreadsheet format) ===")
cf = out / "scores.csv"
rows = [{"name": "Riya", "score": 90}, {"name": "Dev", "score": 84}]
with open(cf, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "score"])
    writer.writeheader()
    writer.writerows(rows)

with open(cf, "r", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        print("  CSV row:", row)
