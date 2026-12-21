def convert(text, from_base):
    n = int(text, from_base)
    return {"binary": format(n, "b"), "octal": format(n, "o"), "decimal": str(n), "hex": format(n, "X")}

print(convert("255", 10))
print(convert("11111111", 2))
print(convert("FF", 16))
print(convert("777", 8))
