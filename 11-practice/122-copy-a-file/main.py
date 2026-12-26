import shutil
from pathlib import Path

source = Path("original.txt")
source.write_text("line one\nline two\nline three\n", encoding="utf-8")

with open(source, "rb") as src, open("copy_manual.txt", "wb") as dst:
    while chunk := src.read(1024):
        dst.write(chunk)

shutil.copy(source, "copy_shutil.txt")

for name in ("original.txt", "copy_manual.txt", "copy_shutil.txt"):
    print(name, Path(name).read_text(encoding="utf-8") == source.read_text(encoding="utf-8"))
    if name != "original.txt":
        Path(name).unlink()
source.unlink()
