# The Ternary Operator

## Definition
The **conditional expression**, often called the ternary operator, is a one-line `if else` that **produces a value**.

## Syntax
```python
value = result_if_true if condition else result_if_false
```

## Flowchart
```mermaid
flowchart TD
    A(["Start"]) --> B{"Is the condition True?"}
    B -->|Yes| C["value = result_if_true"]
    B -->|No| D["value = result_if_false"]
    C --> E(["Use value"])
    D --> E
```

## Example
```python
age = 20
status = "adult" if age >= 18 else "minor"
print(status)
```

## Key points
- Great for simple choices, hard to read when nested.
- It is an expression, so it can be used inside `print()` or a function call.
- For several outcomes use `elif` instead.
