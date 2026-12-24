def with_commas(n):
    digits = str(abs(n))
    parts = []
    while digits:
        parts.append(digits[-3:])
        digits = digits[:-3]
    return ("-" if n < 0 else "") + ",".join(reversed(parts))

for n in (7, 1234, 1234567, -9876543210):
    print(with_commas(n), f"{n:,}")
