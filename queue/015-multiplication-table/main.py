number = 7
for i in range(1, 11):
    print(f"{number} x {i:>2} = {number * i:>3}")

print()
print("    " + "".join(f"{col:>4}" for col in range(1, 7)))
for row in range(1, 7):
    print(f"{row:>3} " + "".join(f"{row * col:>4}" for col in range(1, 7)))
