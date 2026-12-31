marks = {"Ana": 88, "Raj": 72, "Lee": 95}
for name in marks:
    print(name)
for mark in marks.values():
    print(mark, end=" ")
print()
for name, mark in marks.items():
    print(f"{name:<5}{mark}")

print(sum(marks.values()) / len(marks))
print(max(marks, key=marks.get))
for name, mark in sorted(marks.items(), key=lambda p: p[1], reverse=True):
    print(name, mark)
