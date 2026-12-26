square = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

def encode(text):
    out = []
    for ch in text.upper().replace("J", "I"):
        if ch in square:
            i = square.index(ch)
            out.append(f"{i // 5 + 1}{i % 5 + 1}")
    return " ".join(out)

print(encode("Hello"))
print(encode("Python"))
