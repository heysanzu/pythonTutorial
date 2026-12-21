def digit_sum(n):
    total = 0
    n = abs(n)
    while n:
        n, last = divmod(n, 10)
        total += last
    return total

def digital_root(n):
    while n > 9:
        n = digit_sum(n)
    return n

print(digit_sum(4096), digit_sum(999))
print(digital_root(98765))
