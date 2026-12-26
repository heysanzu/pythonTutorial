def max_no_adjacent(nums):
    inc, exc = 0, 0
    for n in nums:
        inc, exc = exc + n, max(inc, exc)
    return max(inc, exc)

print(max_no_adjacent([5, 5, 10, 100, 10, 5]), max_no_adjacent([3, 2, 7, 10]))
