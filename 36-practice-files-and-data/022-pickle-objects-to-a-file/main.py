import pickle
from pathlib import Path

path = Path("state.pkl")
state = {"level": 3, "items": ["sword", "key"], "position": (4, 7)}
with open(path, "wb") as f:
    pickle.dump(state, f)
with open(path, "rb") as f:
    print(pickle.load(f) == state)
path.unlink()
