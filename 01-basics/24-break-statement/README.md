# The break Statement

## Definition
`break` **stops the loop immediately**. Python jumps to the first line after the loop, even if the loop still had items or a true condition.

## Syntax
```python
for item in sequence:
    if stop_condition:
        break
    statement
```

## Flowchart
```mermaid
flowchart TD
    A(["Loop starts"]) --> B{"More items?"}
    B -->|No| F(["Loop ends normally"])
    B -->|Yes| C["Take the next item"]
    C --> D{"Is the break condition True?"}
    D -->|Yes| E["break: leave the loop now"]
    D -->|No| G["Run the rest of the body"]
    G --> B
    E --> H(["Code after the loop"])
    F --> H
```

## Example
```python
for n in [3, 8, 12, 5]:
    if n > 10:
        print("found", n)
        break
```

## Key points
- `break` only leaves the innermost loop.
- Perfect for searching: stop as soon as you find the answer.
