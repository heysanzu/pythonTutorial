# Recursion

## Definition
**Recursion** is when a function **calls itself** to solve a smaller version of the same problem. Every recursive function needs a **base case** that stops the calls.

## Syntax
```python
def factorial(n):
    if n <= 1:          # base case
        return 1
    return n * factorial(n - 1)   # recursive case
```

## Flowchart
```mermaid
flowchart TD
    A(["factorial(n)"]) --> B{"n <= 1? (base case)"}
    B -->|Yes| C["Return 1"]
    B -->|No| D["Call factorial(n - 1)"]
    D --> E["Multiply the answer by n"]
    E --> F(["Return the product"])
    C --> F
```

## Key points
- Without a base case the calls never stop and Python raises `RecursionError`.
- Each call must move closer to the base case.
- Python limits the depth (about 1000), so very deep problems need a loop.
