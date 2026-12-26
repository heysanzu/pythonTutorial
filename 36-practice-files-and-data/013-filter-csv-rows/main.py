import csv
from pathlib import Path

src = Path("all.csv")
src.write_text("name,marks\nAna,88\nRaj,35\nLee,95\nMia,41\n", encoding="utf-8")
with open(src, newline="", encoding="utf-8") as f:
    passed = [r for r in csv.DictReader(f) if int(r["marks"]) >= 40]
print([r["name"] for r in passed])
src.unlink()
