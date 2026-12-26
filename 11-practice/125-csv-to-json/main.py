import csv
import json
from pathlib import Path

path = Path("students.csv")
path.write_text("name,marks,city\nAna,88,Patna\nRaj,72,Delhi\nLee,95,Mumbai\n", encoding="utf-8")

with open(path, newline="", encoding="utf-8") as f:
    rows = [{**row, "marks": int(row["marks"])} for row in csv.DictReader(f)]

print(json.dumps(rows, indent=2))
path.unlink()
