size = 16
for r in range(size):
    print(" " * (size - r - 1) + " ".join("*" if r & c == c else " " for c in range(r + 1)).rstrip())
