nums = [3, 3, 4, 2, 3, 3, 5, 3]
candidate, count = None, 0
for n in nums:
    if count == 0:
        candidate = n
    count += 1 if n == candidate else -1
    print(f"saw {n}: candidate={candidate}, count={count}")
print("majority:", candidate)
