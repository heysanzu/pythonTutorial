def to_binary(text):
    return " ".join(f"{ord(c):08b}" for c in text)

def from_binary(bits):
    return "".join(chr(int(b, 2)) for b in bits.split())

b = to_binary("Hi!")
print(b)
print(from_binary(b))
