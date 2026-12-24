def same(a, b):
    clean = lambda s: "".join(s.lower().split())
    return clean(a) == clean(b)

print(same("Hello World", "hello   world"))
print(same("Python", "Pyth0n"))
