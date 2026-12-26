import base64
import string

ALPHABET = string.ascii_uppercase + string.ascii_lowercase + string.digits + "+/"

def b64(data):
    bits = "".join(f"{b:08b}" for b in data)
    pad = (-len(bits)) % 6
    bits += "0" * pad
    out = "".join(ALPHABET[int(bits[i:i + 6], 2)] for i in range(0, len(bits), 6))
    return out + "=" * ((4 - len(out) % 4) % 4)

for text in ("Man", "Python", "Hi"):
    print(b64(text.encode()), base64.b64encode(text.encode()).decode())
