# Sorting a List

## Definition
`sort()` orders a list **in place**. `sorted()` returns a **new** sorted list and leaves the original alone. Both accept `reverse=True` and a `key` function.

## Syntax
```python
items.sort()
items.sort(reverse=True)
new = sorted(items, key=len)
items.reverse()
```

## Flowchart
```mermaid
flowchart TD
    A(["Need a sorted list"]) --> B{"Keep the original order?"}
    B -->|Yes| C["new_list = sorted(items)"]
    B -->|No| D["items.sort()"]
    C --> E{"Special order?"}
    D --> E
    E -->|Yes| F["Add key=function or reverse=True"]
    E -->|No| G(["Done"])
    F --> G
```

## Key points
- Python's sort is stable: equal items keep their original order.
- All items must be comparable, you cannot sort numbers together with text.
- `key` is called once for each item, for example `key=str.lower`.
