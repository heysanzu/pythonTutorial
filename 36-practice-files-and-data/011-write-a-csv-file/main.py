import csv
from pathlib import Path

path = Path("scores.csv")
with open(path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "score"])
    writer.writerows([["Ana", 92], ["Raj, Jr.", 78], ["Lee", 85]])
print(path.read_text(encoding="utf-8"), end="")
path.unlink()
