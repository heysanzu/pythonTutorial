# The filter() Function

## Definition
`filter(function, iterable)` keeps only the items for which the function returns `True`.

## Syntax
```python
list(filter(lambda n: n % 2 == 0, [1, 2, 3, 4]))
list(filter(None, [0, 1, "", "a"]))   # keeps truthy items
```

## Flowchart
```mermaid
flowchart TD
    A(["filter(test, items)"]) --> B{"More items?"}
    B -->|No| G(["Finished"])
    B -->|Yes| C["Take the next item"]
    C --> D{"test(item) is True?"}
    D -->|Yes| E["Keep the item"]
    D -->|No| F["Drop the item"]
    E --> B
    F --> B
```

## Key points
- Like `map`, it is lazy.
- `[x for x in items if test(x)]` gives the same result.
