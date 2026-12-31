# Set Operations

## Definition
Sets support the operations of school maths: **union**, **intersection**, **difference** and **symmetric difference**.

| Operation | Operator | Method | Result |
|-----------|----------|--------|--------|
| Union | `a or b` as `a \| b` | `a.union(b)` | everything in either |
| Intersection | `a & b` | `a.intersection(b)` | only in both |
| Difference | `a - b` | `a.difference(b)` | in a, not in b |
| Symmetric difference | `a ^ b` | `a.symmetric_difference(b)` | in exactly one |

## Flowchart
```mermaid
flowchart TD
    A(["Two sets a and b"]) --> B{"Which items do you want?"}
    B -->|"All of them"| C["Union"]
    B -->|"Shared by both"| D["Intersection"]
    B -->|"Only in a"| E["Difference a - b"]
    B -->|"In one, not both"| F["Symmetric difference"]
```

## Key points
- `issubset`, `issuperset` and `isdisjoint` compare two sets.
- The operators return a new set, `update()` and friends change the set in place.
