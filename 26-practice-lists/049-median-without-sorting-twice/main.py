a = [1, 3, 8]
b = [2, 4, 6, 10]
merged = sorted(a + b)
mid = len(merged) // 2
print(merged[mid] if len(merged) % 2 else (merged[mid - 1] + merged[mid]) / 2)
