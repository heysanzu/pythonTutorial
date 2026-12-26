from pathlib import Path

path = Path("words.txt")
path.write_text("Programming with Python makes extraordinary projects possible\n", encoding="utf-8")
print(max(path.read_text(encoding="utf-8").split(), key=len))
path.unlink()
