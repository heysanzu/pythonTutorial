import csv
from pathlib import Path

path = Path("students.csv")
rows = [
    {"name": "Ana", "marks": 88},
    {"name": "Raj", "marks": 72},
    {"name": "Lee", "marks": 95},
]

with open(path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "marks"])
    writer.writeheader()
    writer.writerows(rows)

with open(path, newline="", encoding="utf-8") as f:
    students = list(csv.DictReader(f))

for s in students:
    print(s["name"], s["marks"])

average = sum(int(s["marks"]) for s in students) / len(students)
print("average:", round(average, 1))
path.unlink()
