grades = {"Ana": "A", "Raj": "B", "Lee": "A", "Mia": "B", "Sam": "C"}
inverted = {}
for name, grade in grades.items():
    inverted.setdefault(grade, []).append(name)
print(inverted)
