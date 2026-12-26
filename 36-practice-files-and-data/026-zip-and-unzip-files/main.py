import zipfile
from pathlib import Path

Path("one.txt").write_text("hello", encoding="utf-8")
Path("two.txt").write_text("world", encoding="utf-8")
with zipfile.ZipFile("bundle.zip", "w") as z:
    z.write("one.txt")
    z.write("two.txt")
with zipfile.ZipFile("bundle.zip") as z:
    print(z.namelist(), z.read("two.txt"))
for name in ("one.txt", "two.txt", "bundle.zip"):
    Path(name).unlink()
