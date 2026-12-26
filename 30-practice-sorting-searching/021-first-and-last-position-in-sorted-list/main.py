import bisect

def span(nums, target):
    left = bisect.bisect_left(nums, target)
    right = bisect.bisect_right(nums, target)
    return (left, right - 1) if left < right else (-1, -1)

data = [5, 7, 7, 8, 8, 8, 10]
print(span(data, 8), span(data, 7), span(data, 6))
