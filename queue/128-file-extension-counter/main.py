import shutil
from collections import Counter
from pathlib import Path

root = Path("demo_folder")
(root / "sub").mkdir(parents=True, exist_ok=True)
for name in ("a.py", "b.py", "notes.txt", "sub/c.py", "sub/data.csv", "README"):
    (root / name).write_text("x", encoding="utf-8")

counts = Counter(p.suffix or "(none)" for p in root.rglob("*") if p.is_file())
for extension, count in counts.most_common():
    print(f"{extension:<8}{count}")

shutil.rmtree(root)
