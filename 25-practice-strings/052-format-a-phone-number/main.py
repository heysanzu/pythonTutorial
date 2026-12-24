def format_phone(digits):
    digits = "".join(c for c in digits if c.isdigit())
    return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"

print(format_phone("6299268018"))
print(format_phone("123-456-7890"))
