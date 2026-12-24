def is_duck(n):
    return "0" in str(n)[1:]

for n in (3210, 707, 12345, 100, 5005):
    print(n, is_duck(n))
