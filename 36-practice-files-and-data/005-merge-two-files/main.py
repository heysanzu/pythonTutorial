from pathlib import Path

Path("a.txt").write_text("alpha\nbeta\n", encoding="utf-8")
Path("b.txt").write_text("gamma\ndelta\n", encoding="utf-8")
merged = Path("merged.txt")
merged.write_text(Path("a.txt").read_text(encoding="utf-8") + Path("b.txt").read_text(encoding="utf-8"), encoding="utf-8")
print(merged.read_text(encoding="utf-8").split())
for name in ("a.txt", "b.txt", "merged.txt"):
    Path(name).unlink()
