data = "Hello, Python World!".encode()
for offset in range(0, len(data), 8):
    chunk = data[offset:offset + 8]
    hex_part = " ".join(f"{b:02x}" for b in chunk)
    text = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)
    print(f"{offset:04x}  {hex_part:<23}  {text}")
