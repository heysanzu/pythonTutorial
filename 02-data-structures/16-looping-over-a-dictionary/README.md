# Looping over a Dictionary

## Definition
A `for` loop over a dictionary gives its **keys**. Use `.values()` for values or `.items()` for key and value together.

## Syntax
```python
for key in d: ...
for value in d.values(): ...
for key, value in d.items(): ...
```

## Flowchart
```mermaid
flowchart TD
    A(["for ... in d.items()"]) --> B{"Any pairs left?"}
    B -->|Yes| C["Unpack the next pair into key and value"]
    C --> D["Run the loop body"]
    D --> B
    B -->|No| E(["Loop finished"])
```

## Key points
- Do not add or delete keys while looping, loop over `list(d)` if you need to.
- `sorted(d.items())` loops in key order.
