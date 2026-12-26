from pathlib import Path

path = Path("story.txt")
path.write_text("The cat sat on the mat. The cat slept.\n", encoding="utf-8")
path.write_text(path.read_text(encoding="utf-8").replace("cat", "dog"), encoding="utf-8")
print(path.read_text(encoding="utf-8"), end="")
path.unlink()
