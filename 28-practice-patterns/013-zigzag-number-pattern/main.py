n = 4
number = 1
for r in range(n):
    row = list(range(number, number + n))
    number += n
    print(" ".join(f"{x:>2}" for x in (row if r % 2 == 0 else row[::-1])))
