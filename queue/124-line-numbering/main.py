from pathlib import Path

path = Path("code.txt")
path.write_text("import os\nprint('hi')\n\nprint('bye')\n", encoding="utf-8")

with open(path, encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(f"{number:>3}  {line.rstrip()}")

path.unlink()
