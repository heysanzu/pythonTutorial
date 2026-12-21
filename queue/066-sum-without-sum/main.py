def total_loop(numbers):
    total = 0
    for n in numbers:
        total += n
    return total

def total_recursive(numbers):
    return 0 if not numbers else numbers[0] + total_recursive(numbers[1:])

data = [4, 8, 15, 16, 23, 42]
print(total_loop(data), total_recursive(data), sum(data))
