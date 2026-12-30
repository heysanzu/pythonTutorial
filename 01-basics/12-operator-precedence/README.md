# Operator Precedence

## Definition
**Precedence** is the order in which Python evaluates the operators of an expression. Operators higher in the table run first. Brackets always run first.

| Priority | Operators |
|----------|-----------|
| 1 (first) | `( )` brackets |
| 2 | `**` |
| 3 | `+x -x` unary plus and minus |
| 4 | `* / // %` |
| 5 | `+ -` |
| 6 | `== != < > <= >=` `in` `is` |
| 7 | `not` |
| 8 | `and` |
| 9 (last) | `or` |

## Flowchart
```mermaid
flowchart TD
    A(["Expression 2 + 3 * 4 ** 2"]) --> B["Brackets first: none"]
    B --> C["Power: 4 ** 2 = 16"]
    C --> D["Multiply: 3 * 16 = 48"]
    D --> E["Add: 2 + 48 = 50"]
    E --> F(["Result 50"])
```

## Key points
- When unsure, add brackets. They make the code easier to read.
- Operators of the same priority run from left to right, except `**` which runs right to left.
