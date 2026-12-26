import math

total = 0
for n in range(1, 11):
    total += 1 / n ** 2
    print(n, round(total, 6))
print("limit:", round(math.pi ** 2 / 6, 6))
