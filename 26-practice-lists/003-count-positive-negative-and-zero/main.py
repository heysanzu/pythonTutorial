nums = [4, -2, 0, 9, -7, 0, 3, -1]
print("positive:", sum(n > 0 for n in nums))
print("negative:", sum(n < 0 for n in nums))
print("zero:    ", sum(n == 0 for n in nums))
