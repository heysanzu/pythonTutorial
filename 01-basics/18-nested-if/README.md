# Nested if

## Definition
A **nested if** is an `if` statement inside another `if` (or `else`). The inner condition is only checked when the outer condition allows it.

## Syntax
```python
if outer_condition:
    if inner_condition:
        block_a
    else:
        block_b
else:
    block_c
```

## Flowchart
```mermaid
flowchart TD
    A(["Start"]) --> B{"Outer condition?"}
    B -->|No| C["Run block C"]
    B -->|Yes| D{"Inner condition?"}
    D -->|Yes| E["Run block A"]
    D -->|No| F["Run block B"]
    C --> G(["Next statement"])
    E --> G
    F --> G
```

## Example
```python
age = 20
has_id = True
if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("Show your ID")
else:
    print("Too young")
```

## Key points
- Each level adds 4 more spaces of indentation.
- Deep nesting is hard to read. Often `and` can replace two levels: `if age >= 18 and has_id:`.
