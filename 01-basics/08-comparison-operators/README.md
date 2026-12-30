# Comparison Operators

## Definition
**Comparison operators** compare two values and give a `bool`: `True` or `False`.

| Operator | Meaning | Example | Result |
|----------|---------|---------|--------|
| `==` | equal to | `5 == 5` | `True` |
| `!=` | not equal to | `5 != 3` | `True` |
| `<` | less than | `3 < 5` | `True` |
| `>` | greater than | `3 > 5` | `False` |
| `<=` | less than or equal | `5 <= 5` | `True` |
| `>=` | greater than or equal | `4 >= 5` | `False` |

## Flowchart
```mermaid
flowchart TD
    A(["Left value and right value"]) --> B["Apply the comparison"]
    B --> C{"Is the relation true?"}
    C -->|Yes| D["True"]
    C -->|No| E["False"]
```

## Key points
- `=` assigns, `==` compares. Mixing them up is a very common mistake.
- You can chain comparisons: `1 < x < 10`.
- Strings compare alphabetically: `"apple" < "banana"` is `True`.
