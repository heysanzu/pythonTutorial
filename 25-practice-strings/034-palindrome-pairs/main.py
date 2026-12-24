words = ["abcd", "dcba", "lls", "s", "sssll"]
pairs = [(a, b) for a in words for b in words if a != b and (a + b) == (a + b)[::-1]]
print(pairs)
