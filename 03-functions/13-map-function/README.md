# The map() Function

## Definition
`map(function, iterable)` applies a function to **every item** and gives back the results one by one. Wrap it in `list()` to see them.

## Syntax
```python
list(map(str.upper, ["a", "b"]))
list(map(lambda n: n * 2, [1, 2, 3]))
```

## Flowchart
```mermaid
flowchart TD
    A(["map(function, items)"]) --> B{"More items?"}
    B -->|Yes| C["Take the next item"]
    C --> D["Call function(item)"]
    D --> E["Produce the result"]
    E --> B
    B -->|No| F(["Finished"])
```

## Key points
- `map` is lazy: nothing is calculated until you loop over it or call `list()`.
- A list comprehension does the same job and is often easier to read.
