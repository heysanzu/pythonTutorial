from pathlib import Path

path = Path("sample.txt")
path.write_text("Python is simple.\nPython is powerful.\n\nKeep practising daily.\n", encoding="utf-8")

text = path.read_text(encoding="utf-8")
lines = text.splitlines()
print("lines:", len(lines))
print("non-empty lines:", sum(1 for line in lines if line.strip()))
print("words:", len(text.split()))
print("characters:", len(text))

path.unlink()
