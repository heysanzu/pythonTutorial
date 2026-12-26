import csv
from pathlib import Path

path = Path("people.csv")
path.write_text("name,age,city\nAna,21,Patna\nRaj,25,Delhi\n", encoding="utf-8")
with open(path, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
print(rows)
path.unlink()
