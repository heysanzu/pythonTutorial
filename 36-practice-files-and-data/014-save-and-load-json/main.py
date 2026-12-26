import json
from pathlib import Path

path = Path("config.json")
settings = {"theme": "dark", "fontSize": 14, "tabs": ["home", "ide"]}
with open(path, "w", encoding="utf-8") as f:
    json.dump(settings, f, indent=2)
with open(path, encoding="utf-8") as f:
    print(json.load(f) == settings)
print(path.read_text(encoding="utf-8"))
path.unlink()
