nums = [56, 12, 101, 9, 30, 88]
print(sorted(nums, key=lambda n: (sum(map(int, str(n))), n)))
