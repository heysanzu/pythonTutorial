for row in range(1, 4):
    for col in range(1, 4):
        print(row * col, end=" ")
    print()

for i in range(1, 5):
    print("*" * i)

for i in range(1, 4):
    for j in range(1, 4):
        if i == j:
            continue
        print(f"({i}, {j})", end=" ")
    print()

count = 0
for a in range(5):
    for b in range(4):
        count += 1
print("body ran", count, "times")
