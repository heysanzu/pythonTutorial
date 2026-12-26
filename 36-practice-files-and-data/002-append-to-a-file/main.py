from pathlib import Path

path = Path("log.txt")
path.write_text("start\n", encoding="utf-8")
for event in ("login", "upload", "logout"):
    with open(path, "a", encoding="utf-8") as f:
        f.write(event + "\n")
print(path.read_text(encoding="utf-8").split())
path.unlink()
