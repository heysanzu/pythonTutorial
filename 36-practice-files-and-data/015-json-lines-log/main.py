import json
from pathlib import Path

path = Path("events.jsonl")
with open(path, "w", encoding="utf-8") as f:
    for event in ({"user": "ana", "action": "login"}, {"user": "raj", "action": "upload", "size": 120}):
        f.write(json.dumps(event) + "\n")
for line in path.read_text(encoding="utf-8").splitlines():
    print(json.loads(line))
path.unlink()
