from pathlib import Path

path = Path("text.txt")
path.write_text("short\nthis is a considerably longer line\nmedium length\n", encoding="utf-8")

lines = path.read_text(encoding="utf-8").splitlines()
number, line = max(enumerate(lines, start=1), key=lambda pair: len(pair[1]))
print(f"line {number} has {len(line)} characters: {line}")

path.unlink()
