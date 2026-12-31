# Dictionary Methods

## Definition
Dictionaries come with methods to list their contents, update them and remove entries.

| Method | Purpose |
|--------|---------|
| `keys()` | all keys |
| `values()` | all values |
| `items()` | key and value pairs |
| `get(k, default)` | safe lookup |
| `setdefault(k, v)` | set only if the key is missing |
| `update(other)` | merge in another dictionary |
| `pop(k)` | remove a key and return its value |
| `copy()` | shallow copy |

## Flowchart
```mermaid
flowchart TD
    A(["Need information from a dictionary"]) --> B{"What do you need?"}
    B -->|"Just the keys"| C["d.keys()"]
    B -->|"Just the values"| D["d.values()"]
    B -->|"Both"| E["d.items()"]
    B -->|"One value safely"| F["d.get(key, default)"]
```

## Key points
- `keys()`, `values()` and `items()` are live views, they follow later changes.
- `a | b` (Python 3.9+) merges two dictionaries into a new one.
