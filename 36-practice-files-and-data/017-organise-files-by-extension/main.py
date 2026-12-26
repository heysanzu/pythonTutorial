import shutil
from pathlib import Path

root = Path("messy")
root.mkdir(exist_ok=True)
for name in ("a.txt", "b.py", "c.txt", "d.csv", "e.py"):
    (root / name).write_text("x", encoding="utf-8")
for f in list(root.iterdir()):
    folder = root / f.suffix.lstrip(".")
    folder.mkdir(exist_ok=True)
    shutil.move(str(f), folder / f.name)
print(sorted(str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()))
shutil.rmtree(root)
