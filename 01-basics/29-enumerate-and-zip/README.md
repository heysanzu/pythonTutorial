# Loops with enumerate() and zip()

## Definition
- `enumerate(items)` gives **the index and the item** together.
- `zip(a, b)` walks through **several sequences at the same time**, pairing their items.

## Syntax
```python
for index, item in enumerate(items, start=1):
    ...

for x, y in zip(list_a, list_b):
    ...
```

## Flowchart
```mermaid
flowchart TD
    A(["Two lists: names and marks"]) --> B["zip pairs the first of each, then the second, and so on"]
    B --> C{"Any pairs left?"}
    C -->|Yes| D["Unpack a pair into two variables"]
    D --> E["Run the loop body"]
    E --> C
    C -->|No| F(["Loop finished"])
```

## Key points
- `enumerate` replaces `range(len(items))` and is easier to read.
- `zip` stops at the shortest sequence.
- `dict(zip(keys, values))` builds a dictionary from two lists.
