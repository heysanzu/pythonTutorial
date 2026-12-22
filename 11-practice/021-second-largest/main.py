def second_largest(numbers):
    first = second = None
    for n in numbers:
        if first is None or n > first:
            first, second = n, first
        elif n != first and (second is None or n > second):
            second = n
    return second

print(second_largest([12, 35, 1, 10, 34, 1]))
print(second_largest([5, 5, 5]))
print(second_largest([-4, -9, -1]))
print(sorted(set([12, 35, 1, 10, 34, 1]))[-2])
