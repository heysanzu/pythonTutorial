marks = [45, 78, 32, 91, 60, 38, 85]
print([m for m in marks if m >= 40])
print(len(marks) - len([m for m in marks if m >= 40]), "failed")
