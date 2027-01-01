# The return Statement

## Definition
`return` sends a value back to the code that called the function and **ends the function immediately**. A function without `return` gives back `None`.

## Syntax
```python
def square(n):
    return n * n

result = square(6)
```

## Flowchart
```mermaid
flowchart TD
    A(["result = square(6)"]) --> B["Run the function body"]
    B --> C{"Reached return?"}
    C -->|Yes| D["Stop and send the value back"]
    C -->|No| E["End of body: return None"]
    D --> F(["result holds the value"])
    E --> F
```

## Key points
- `print()` shows a value, `return` hands it back so you can use it again.
- Code after `return` never runs.
- A function can have several `return` statements, for example inside an `if`.
