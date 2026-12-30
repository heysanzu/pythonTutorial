# Arithmetic Operators

## Definition
**Arithmetic operators** do maths on numbers.

| Operator | Name | Example | Result |
|----------|------|---------|--------|
| `+` | addition | `7 + 2` | `9` |
| `-` | subtraction | `7 - 2` | `5` |
| `*` | multiplication | `7 * 2` | `14` |
| `/` | division (always a float) | `7 / 2` | `3.5` |
| `//` | floor division | `7 // 2` | `3` |
| `%` | remainder (modulo) | `7 % 2` | `1` |
| `**` | power | `7 ** 2` | `49` |

## Flowchart
```mermaid
flowchart TD
    A(["Two numbers a and b"]) --> B{"Which operator?"}
    B -->|"+ - *"| C["Normal result"]
    B -->|"/"| D["Float result"]
    B -->|"//"| E["Whole number part of a / b"]
    B -->|"%"| F["What is left over"]
    B -->|"**"| G["a to the power b"]
```

## Key points
- `%` is great for checking even or odd and for wrapping around.
- Division by zero raises `ZeroDivisionError`.
- Order of work: `**` first, then `* / // %`, then `+ -`.
