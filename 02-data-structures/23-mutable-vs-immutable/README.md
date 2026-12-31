# Mutable and Immutable Types

## Definition
A **mutable** object can be changed after it is created. An **immutable** object cannot: any "change" creates a new object.

| Mutable | Immutable |
|---------|-----------|
| `list`, `dict`, `set` | `int`, `float`, `str`, `tuple`, `bool`, `frozenset` |

## Flowchart
```mermaid
flowchart TD
    A(["You change a value"]) --> B{"Is the type mutable?"}
    B -->|"Yes: list, dict, set"| C["The same object is modified in place"]
    B -->|"No: int, str, tuple"| D["A new object is created"]
    C --> E["Every name pointing to it sees the change"]
    D --> F["The old object is left unchanged"]
```

## Key points
- Only immutable (hashable) objects can be dictionary keys or set items.
- A function that changes a list argument changes the caller's list too.
- Use `id()` to see whether two names point to the same object.
