from pathlib import Path

path = Path("data.bin")
path.write_bytes(bytes([0, 1, 2, 255, 128]))
data = path.read_bytes()
print(list(data), len(data))
path.unlink()
