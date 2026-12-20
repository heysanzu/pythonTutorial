from pathlib import Path

path = Path("notes.txt")

with open(path, "w", encoding="utf-8") as f:
    f.write("line one\n")
    f.write("line two\n")

with open(path, "a", encoding="utf-8") as f:
    f.write("line three\n")

with open(path, encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(number, line.strip())

print(path.exists(), path.stat().st_size, "bytes")
path.unlink()
