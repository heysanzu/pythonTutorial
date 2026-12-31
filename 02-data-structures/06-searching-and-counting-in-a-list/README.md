# Searching and Counting in a List

## Definition
Use `in` to test whether a value exists, `index()` to find its position, and `count()` to see how many times it appears. Built-ins `len`, `min`, `max` and `sum` describe the whole list.

## Syntax
```python
x in items
items.index(x)
items.count(x)
len(items), min(items), max(items), sum(items)
```

## Flowchart
```mermaid
flowchart TD
    A(["Look for x in items"]) --> B{"x in items?"}
    B -->|No| C["Not found, index would raise ValueError"]
    B -->|Yes| D["index(x) gives the first position"]
    D --> E["count(x) says how many copies"]
    C --> F(["End"])
    E --> F
```

## Key points
- `in` on a list checks every item (slow for big lists). Use a set for fast lookups.
- `index()` returns only the first match.
