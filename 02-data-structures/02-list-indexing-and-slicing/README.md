# List Indexing and Slicing

## Definition
**Indexing** picks one item by its position. **Slicing** takes a part of the list with `[start:stop:step]` and gives a new list.

## Syntax
```python
items[0]        # first item
items[-1]       # last item
items[1:4]      # index 1 up to 3
items[::2]      # every second item
items[::-1]     # reversed copy
```

## Flowchart
```mermaid
flowchart TD
    A(["items[start:stop:step]"]) --> B["Start at start (default 0)"]
    B --> C{"Index is before stop?"}
    C -->|Yes| D["Take the item"]
    D --> E["Move on by step"]
    E --> C
    C -->|No| F(["Return the collected items as a new list"])
```

## Key points
- The stop index is **not** included.
- Negative indexes count from the end: `-1` is the last item.
- An index that is too large raises `IndexError`, but a slice never does.
