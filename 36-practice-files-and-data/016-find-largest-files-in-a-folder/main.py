from pathlib import Path

root = Path("demo")
root.mkdir(exist_ok=True)
for name, size in (("a.txt", 10), ("b.txt", 500), ("c.txt", 120)):
    (root / name).write_text("x" * size, encoding="utf-8")
files = sorted(root.rglob("*.txt"), key=lambda p: p.stat().st_size, reverse=True)
print([(p.name, p.stat().st_size) for p in files])
for p in files:
    p.unlink()
root.rmdir()
