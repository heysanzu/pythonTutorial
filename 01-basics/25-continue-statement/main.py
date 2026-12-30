for n in range(1, 8):
    if n % 2 == 0:
        continue
    print(n, end=" ")
print()

total = 0
for mark in [72, -1, 85, 0, 91, -5]:
    if mark <= 0:
        continue
    total += mark
print("sum of valid marks:", total)

for word in ["apple", "", "kiwi", "", "fig"]:
    if not word:
        continue
    print(word.upper())

i = 0
while i < 6:
    i += 1
    if i == 3:
        continue
    print("i =", i)
