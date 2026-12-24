def positions(text):
    return [ord(c) - ord("a") + 1 for c in text.lower() if c.isalpha()]

print(positions("python"))
print(sum(positions("hello")))
