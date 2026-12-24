marks = {"Ana": {"maths": 90, "python": 95}, "Raj": {"maths": 70, "python": 82}}
for name, subjects in marks.items():
    total = sum(subjects.values())
    print(f"{name:<5} total={total} average={total / len(subjects):.1f}")
