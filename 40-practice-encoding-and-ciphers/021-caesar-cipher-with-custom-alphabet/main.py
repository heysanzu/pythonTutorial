def shift(text, key, alphabet="abcdefghijklmnopqrstuvwxyz0123456789"):
    out = []
    for ch in text.lower():
        out.append(alphabet[(alphabet.index(ch) + key) % len(alphabet)] if ch in alphabet else ch)
    return "".join(out)

secret = shift("python 3 rocks", 5)
print(secret, "->", shift(secret, -5))
