def count_digits(n):
    return 1 if n < 10 else 1 + count_digits(n // 10)

def reverse_number(n, acc=0):
    return acc if n == 0 else reverse_number(n // 10, acc * 10 + n % 10)

print(count_digits(987654), reverse_number(12345))
