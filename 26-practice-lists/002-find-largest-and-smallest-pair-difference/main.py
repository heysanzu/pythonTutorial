nums = [14, 3, 21, 8, 30, 11]
ordered = sorted(nums)
print("largest difference:", ordered[-1] - ordered[0])
print("smallest difference:", min(b - a for a, b in zip(ordered, ordered[1:])))
