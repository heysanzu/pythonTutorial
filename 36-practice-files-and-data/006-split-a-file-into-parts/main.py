from pathlib import Path

lines = [f"line {i}" for i in range(1, 8)]
Path("big.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
size = 3
for i in range(0, len(lines), size):
    part = Path(f"part{i // size + 1}.txt")
    part.write_text("\n".join(lines[i:i + size]) + "\n", encoding="utf-8")
    print(part.name, part.read_text(encoding="utf-8").split("\n")[:-1])
    part.unlink()
Path("big.txt").unlink()
