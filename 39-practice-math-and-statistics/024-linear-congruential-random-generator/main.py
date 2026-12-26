seed = 42
nums = []
for _ in range(10):
    seed = (1103515245 * seed + 12345) % 2 ** 31
    nums.append(seed % 100)
print(nums)
