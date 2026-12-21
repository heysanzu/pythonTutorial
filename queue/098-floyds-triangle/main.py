rows = 6
number = 1

for i in range(1, rows + 1):
    line = []
    for _ in range(i):
        line.append(f"{number:>3}")
        number += 1
    print("".join(line))
