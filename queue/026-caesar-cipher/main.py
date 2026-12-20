def shift_text(text, shift):
    result = []
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            result.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            result.append(ch)
    return "".join(result)

secret = shift_text("Hello, World!", 3)
print(secret)
print(shift_text(secret, -3))

for guess in range(1, 4):
    print(guess, shift_text("Khoor", -guess))
