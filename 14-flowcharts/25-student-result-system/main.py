def result(marks):
    total = 0
    i = 0
    while i < 5:
        total += marks[i]
        i += 1
    percentage = total / 5
    status = "Pass" if percentage >= 40 else "Fail"
    return f"{status} ({percentage:.1f}%)"

print(result([78, 85, 62, 90, 71]))
print(result([30, 35, 28, 45, 20]))
