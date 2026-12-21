names = ["Ana", "Raj", "Lee"]
marks = [88, 72, 95]

pairs = list(zip(names, marks))
print(pairs)

back_names, back_marks = zip(*pairs)
print(back_names, back_marks)
print(dict(pairs))
