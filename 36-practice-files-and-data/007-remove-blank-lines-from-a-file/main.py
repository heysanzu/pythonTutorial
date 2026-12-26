from pathlib import Path

path = Path("messy.txt")
path.write_text("one\n\n\ntwo\n   \nthree\n", encoding="utf-8")
clean = [line for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
path.write_text("\n".join(clean) + "\n", encoding="utf-8")
print(clean)
path.unlink()
