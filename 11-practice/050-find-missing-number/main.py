from functools import reduce
from operator import xor

def missing_by_sum(numbers):
    n = len(numbers) + 1
    return n * (n + 1) // 2 - sum(numbers)

def missing_by_xor(numbers):
    n = len(numbers) + 1
    return reduce(xor, range(1, n + 1)) ^ reduce(xor, numbers, 0)

data = [1, 2, 4, 5, 6, 7, 9, 10, 3]
print(missing_by_sum(data), missing_by_xor(data))
print(missing_by_sum([2, 3, 4, 5]))
