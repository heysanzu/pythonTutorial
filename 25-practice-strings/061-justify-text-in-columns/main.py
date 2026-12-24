rows = [("Name", "Marks", "Grade"), ("Ana", 88, "A"), ("Raj", 72, "B"), ("Lee", 95, "A")]
for name, marks, grade in rows:
    print(f"{name:<8}{marks!s:>6}{grade:>7}")
