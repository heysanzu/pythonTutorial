marks = {"Ana": 88, "Raj": 72, "Lee": 95, "Mia": 72}

by_marks = dict(sorted(marks.items(), key=lambda item: item[1], reverse=True))
print(by_marks)

for rank, (name, score) in enumerate(by_marks.items(), start=1):
    print(rank, name, score)
