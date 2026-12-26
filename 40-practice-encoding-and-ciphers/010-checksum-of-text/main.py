import zlib

def checksum(text):
    return sum(text.encode()) % 256

for text in ("hello", "hellp", "Hello"):
    print(text, checksum(text), zlib.crc32(text.encode()))
