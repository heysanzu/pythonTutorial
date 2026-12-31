# List Comprehension

## Definition
A **list comprehension** builds a new list from an existing sequence in a single, readable line. It can transform items and filter them.

## Syntax
```python
[expression for item in sequence]
[expression for item in sequence if condition]
```

## Flowchart
```mermaid
flowchart TD
    A(["Start with an empty result list"]) --> B{"More items in the sequence?"}
    B -->|No| G(["Return the list"])
    B -->|Yes| C["Take the next item"]
    C --> D{"Condition True? (if there is one)"}
    D -->|No| B
    D -->|Yes| E["Calculate the expression"]
    E --> F["Add it to the result"]
    F --> B
```

## Example
```python
squares = [n * n for n in range(6)]
evens = [n for n in range(10) if n % 2 == 0]
```

## Key points
- It is usually shorter and a little faster than a loop with `append`.
- Keep it simple: if it needs more than one condition or a nested loop, use a normal `for`.
