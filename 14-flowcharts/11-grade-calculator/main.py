def grade(marks):
    average = sum(marks) / len(marks)
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 50:
        return "C"
    return "Fail"

for marks in ([95, 92, 90], [80, 70, 78], [55, 50, 60], [30, 40, 20]):
    print(marks, grade(marks))
