import csv
from pathlib import Path

path = Path("marks.csv")
path.write_text("name,maths,python\nAna,90,95\nRaj,70,82\nLee,88,91\n", encoding="utf-8")
with open(path, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
for subject in ("maths", "python"):
    print(subject, round(sum(int(r[subject]) for r in rows) / len(rows), 2))
path.unlink()
