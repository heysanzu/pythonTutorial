def remove_value(nums, value):
    write = 0
    for n in nums:
        if n != value:
            nums[write] = n
            write += 1
    return write

data = [3, 2, 2, 3, 4, 3, 5]
k = remove_value(data, 3)
print(k, data[:k])
