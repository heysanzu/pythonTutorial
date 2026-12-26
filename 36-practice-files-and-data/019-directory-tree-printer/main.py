import shutil
from pathlib import Path

root = Path("project")
(root / "src" / "utils").mkdir(parents=True, exist_ok=True)
for name in ("README.md", "src/main.py", "src/utils/helpers.py", "src/utils/io.py"):
    (root / name).write_text("", encoding="utf-8")

def tree(path, indent=0):
    for child in sorted(path.iterdir()):
        print("  " * indent + child.name + ("/" if child.is_dir() else ""))
        if child.is_dir():
            tree(child, indent + 1)

tree(root)
shutil.rmtree(root)
