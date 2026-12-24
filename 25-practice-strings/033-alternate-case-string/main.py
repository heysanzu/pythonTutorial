def alternate(text):
    return "".join(c.upper() if i % 2 == 0 else c.lower() for i, c in enumerate(text))

print(alternate("python programming"))
