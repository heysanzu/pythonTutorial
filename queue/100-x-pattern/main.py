size = 9

for i in range(size):
    print("".join("*" if i == j or i + j == size - 1 else " " for j in range(size)).rstrip())
