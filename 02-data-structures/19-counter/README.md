# Counter

## Definition
`Counter` (from `collections`) is a dictionary specialised for **counting things**. Give it any sequence and it counts how many times each item appears.

## Syntax
```python
from collections import Counter
counts = Counter("banana")
counts.most_common(2)
```

## Flowchart
```mermaid
flowchart TD
    A(["Counter(sequence)"]) --> B{"More items?"}
    B -->|Yes| C["Take the next item"]
    C --> D["Add 1 to its count"]
    D --> B
    B -->|No| E(["A dictionary of item: count"])
```

## Key points
- Missing items count as `0`, no `KeyError`.
- `most_common(n)` returns the `n` biggest counts.
- Counters can be added and subtracted.
