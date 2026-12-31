# Tuple Unpacking

## Definition
**Unpacking** assigns the items of a tuple (or list) to several variables in one statement. A `*` variable collects the leftovers.

## Syntax
```python
x, y = (4, 7)
first, *rest = [1, 2, 3, 4]
a, b = b, a            # swap
```

## Flowchart
```mermaid
flowchart TD
    A(["a, b, c = (1, 2, 3)"]) --> B{"Same number of names and items?"}
    B -->|Yes| C["Each name gets one item"]
    B -->|No| D["ValueError, unless one name uses *"]
    C --> E(["a=1, b=2, c=3"])
```

## Key points
- Use `_` for a value you do not need.
- Unpacking works in `for` loops: `for name, mark in pairs`.
