# Logical Operators

## Definition
**Logical operators** combine conditions: `and`, `or` and `not`.

| `a` | `b` | `a and b` | `a or b` |
|-----|-----|-----------|----------|
| True | True | True | True |
| True | False | False | True |
| False | True | False | True |
| False | False | False | False |

`not a` flips the value: `not True` is `False`.

## Flowchart
```mermaid
flowchart TD
    A(["Condition a"]) --> B{"Operator?"}
    B -->|and| C{"Is a True?"}
    C -->|No| D["False, b is not checked"]
    C -->|Yes| E["Result is the value of b"]
    B -->|or| F{"Is a True?"}
    F -->|Yes| G["True, b is not checked"]
    F -->|No| H["Result is the value of b"]
    B -->|not| I["Opposite of a"]
```

## Key points
- Python stops early (short circuit): in `a and b`, `b` is skipped when `a` is false.
- `and` and `or` actually return one of the values, not always `True` or `False`.
- Use brackets when mixing them: `(a or b) and c`.
