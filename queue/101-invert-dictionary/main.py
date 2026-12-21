grades = {"Ana": "A", "Raj": "B", "Lee": "A", "Mia": "C"}

print({value: key for key, value in {"a": 1, "b": 2}.items()})

inverted = {}
for name, grade in grades.items():
    inverted.setdefault(grade, []).append(name)
print(inverted)
