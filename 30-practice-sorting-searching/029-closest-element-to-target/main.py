import bisect

def closest(nums, target):
    i = bisect.bisect_left(nums, target)
    candidates = nums[max(0, i - 1):i + 1]
    return min(candidates, key=lambda n: abs(n - target))

data = [1, 4, 8, 15, 23, 42]
print(closest(data, 10), closest(data, 100), closest(data, -5), closest(data, 19))
