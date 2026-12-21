def result(marks):
    if marks >= 40:
        return "Pass"
    else:
        return "Fail"

for marks in (72, 40, 39, 5):
    print(marks, result(marks))
