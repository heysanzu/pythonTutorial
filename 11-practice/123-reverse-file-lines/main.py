from pathlib import Path

path = Path("poem.txt")
path.write_text("first\nsecond\nthird\n", encoding="utf-8")

lines = path.read_text(encoding="utf-8").splitlines()
print(lines[::-1])
print([line[::-1] for line in lines])

path.write_text("\n".join(reversed(lines)) + "\n", encoding="utf-8")
print(path.read_text(encoding="utf-8"), end="")
path.unlink()
