def move_zeros(numbers):
    non_zero = [n for n in numbers if n != 0]
    return non_zero + [0] * (len(numbers) - len(non_zero))

print(move_zeros([0, 1, 0, 3, 12]))
print(sorted([0, 1, 0, 3, 12], key=lambda n: n == 0))
