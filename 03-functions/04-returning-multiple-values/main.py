def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([4, 9, 1, 7])
print(low, high)
both = min_max([4, 9, 1, 7])
print(both, type(both).__name__)

def stats(numbers):
    total = sum(numbers)
    return {"total": total, "mean": total / len(numbers), "count": len(numbers)}

print(stats([2, 4, 6]))

def divide(a, b):
    return a // b, a % b

quotient, remainder = divide(17, 5)
print(quotient, remainder)
_, only_remainder = divide(20, 6)
print(only_remainder)
