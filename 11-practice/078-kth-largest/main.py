import heapq

def kth_largest(nums, k):
    return heapq.nlargest(k, nums)[-1]

data = [3, 2, 1, 5, 6, 4, 9, 8]
print(kth_largest(data, 3))
print(sorted(data, reverse=True)[2])
