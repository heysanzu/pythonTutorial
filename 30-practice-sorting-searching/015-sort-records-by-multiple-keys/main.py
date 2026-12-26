students = [{"name": "Raj", "grade": "B"}, {"name": "Ana", "grade": "A"}, {"name": "Lee", "grade": "A"}, {"name": "Mia", "grade": "B"}]
for s in sorted(students, key=lambda s: (s["grade"], s["name"])):
    print(s["grade"], s["name"])
