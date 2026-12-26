def vigenere(text, key, decrypt=False):
    out, i = [], 0
    for ch in text:
        if ch.isalpha():
            shift = ord(key[i % len(key)].lower()) - 97
            shift = -shift if decrypt else shift
            base = 65 if ch.isupper() else 97
            out.append(chr((ord(ch) - base + shift) % 26 + base))
            i += 1
        else:
            out.append(ch)
    return "".join(out)

secret = vigenere("Attack at dawn!", "lemon")
print(secret, "->", vigenere(secret, "lemon", decrypt=True))
