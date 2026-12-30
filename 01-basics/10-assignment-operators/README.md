# Assignment Operators

## Definition
**Assignment operators** store a value in a variable. The shortcut forms update a variable using its own value.

| Operator | Same as |
|----------|---------|
| `x = 5` | store 5 in x |
| `x += 3` | `x = x + 3` |
| `x -= 3` | `x = x - 3` |
| `x *= 3` | `x = x * 3` |
| `x /= 3` | `x = x / 3` |
| `x //= 3` | `x = x // 3` |
| `x %= 3` | `x = x % 3` |
| `x **= 3` | `x = x ** 3` |

## Flowchart
```mermaid
flowchart TD
    A(["x += 3"]) --> B["Read the current value of x"]
    B --> C["Add 3 to it"]
    C --> D["Store the result back in x"]
    D --> E(["x has its new value"])
```

## Key points
- `+=` also works on text: `s += "!"` adds to the end.
- The walrus operator `:=` assigns inside an expression.
