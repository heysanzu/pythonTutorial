from pathlib import Path

path = Path("poem.txt")
path.write_text("Roses are red\nViolets are blue\nPython is great\nAnd so are you\n", encoding="utf-8")
text = path.read_text(encoding="utf-8")
print("lines:", len(text.splitlines()), "words:", len(text.split()), "characters:", len(text))
path.unlink()
