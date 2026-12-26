def isbn10(code):
    digits = [10 if c == "X" else int(c) for c in code.replace("-", "")]
    return len(digits) == 10 and sum((10 - i) * d for i, d in enumerate(digits)) % 11 == 0

def isbn13(code):
    digits = [int(c) for c in code.replace("-", "")]
    return len(digits) == 13 and sum(d * (1 if i % 2 == 0 else 3) for i, d in enumerate(digits)) % 10 == 0

print(isbn10("0-306-40615-2"), isbn10("0-306-40615-3"))
print(isbn13("978-3-16-148410-0"), isbn13("978-3-16-148410-1"))
