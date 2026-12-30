def grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "Fail"

for marks in (95, 78, 50, 41, 12):
    print(marks, grade(marks))

hour = 15
if hour < 12:
    print("Good morning")
elif hour < 17:
    print("Good afternoon")
else:
    print("Good evening")

n = 0
if n > 0:
    print("positive")
elif n < 0:
    print("negative")
else:
    print("zero")
