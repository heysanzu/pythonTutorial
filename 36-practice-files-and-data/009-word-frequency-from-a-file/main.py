import re
from collections import Counter
from pathlib import Path

path = Path("speech.txt")
path.write_text("We shall fight on the beaches, we shall fight on the landing grounds, we shall never surrender.\n", encoding="utf-8")
words = re.findall(r"[a-z']+", path.read_text(encoding="utf-8").lower())
print(Counter(words).most_common(3))
path.unlink()
