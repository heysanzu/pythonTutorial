# Nested Loops

## Definition
A **nested loop** is a loop inside another loop. For every single round of the outer loop, the inner loop runs completely.

## Syntax
```python
for outer in outer_sequence:
    for inner in inner_sequence:
        statement
```

## Flowchart
```mermaid
flowchart TD
    A(["Start"]) --> B{"Outer loop: more items?"}
    B -->|No| H(["Done"])
    B -->|Yes| C["Take the next outer item"]
    C --> D{"Inner loop: more items?"}
    D -->|Yes| E["Take the next inner item"]
    E --> F["Run the body"]
    F --> D
    D -->|No| B
```

## Example
```python
for row in range(1, 4):
    for col in range(1, 4):
        print(row * col, end=" ")
    print()
```

## Key points
- The body runs `outer count x inner count` times.
- Great for tables, grids and patterns.
- `break` only leaves the inner loop.
