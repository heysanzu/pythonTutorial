a, b = 2, 1
terms = []
for _ in range(12):
    terms.append(a)
    a, b = b, a + b
print(terms)
