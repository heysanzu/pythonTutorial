text = "PyThOn Is FuN"
letters = [c for c in text if c.isalpha()]
flips = sum(a.isupper() != b.isupper() for a, b in zip(letters, letters[1:]))
print(flips)
