import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "scratch.txt"
    path.write_text("temporary data", encoding="utf-8")
    print(path.name, path.read_text(encoding="utf-8"))
print("folder removed:", not Path(folder).exists())
