from pathlib import Path

path = Path("large.txt")
path.write_text("0123456789" * 5, encoding="utf-8")
with open(path, encoding="utf-8") as f:
    chunks = []
    while chunk := f.read(16):
        chunks.append(chunk)
print([len(c) for c in chunks])
path.unlink()
