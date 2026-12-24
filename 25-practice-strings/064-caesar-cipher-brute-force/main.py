def shift(text, k):
    out = []
    for c in text:
        if c.isalpha():
            base = ord("A") if c.isupper() else ord("a")
            out.append(chr((ord(c) - base + k) % 26 + base))
        else:
            out.append(c)
    return "".join(out)

secret = shift("meet me at noon", 7)
print("secret:", secret)
for k in range(1, 26):
    print(f"shift {k:>2}: {shift(secret, -k)}")
