from pathlib import Path

root = Path("photos")
root.mkdir(exist_ok=True)
for name in ("IMG_9.jpg", "IMG_2.jpg", "IMG_5.jpg"):
    (root / name).write_text("", encoding="utf-8")
for i, f in enumerate(sorted(root.glob("*.jpg")), start=1):
    f.rename(root / f"holiday_{i:02d}.jpg")
print(sorted(p.name for p in root.iterdir()))
for p in root.iterdir():
    p.unlink()
root.rmdir()
