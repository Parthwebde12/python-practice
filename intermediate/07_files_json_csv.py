"""07 - File Handling, JSON & CSV."""

import csv
import json
from pathlib import Path

out = Path(__file__).parent / "_sample_output"
out.mkdir(exist_ok=True)

# Text file
txt = out / "note.txt"
txt.write_text("Hello Python!\n", encoding="utf-8")
print("TXT:", txt.read_text(encoding="utf-8").strip())

# JSON
js = out / "user.json"
with open(js, "w", encoding="utf-8") as f:
    json.dump({"name": "Asha", "role": "dev"}, f)
with open(js, "r", encoding="utf-8") as f:
    print("JSON:", json.load(f))

# CSV
cf = out / "scores.csv"
with open(cf, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["name", "score"])
    w.writeheader()
    w.writerow({"name": "Riya", "score": 90})
with open(cf, "r", encoding="utf-8") as f:
    print("CSV:", list(csv.DictReader(f)))
