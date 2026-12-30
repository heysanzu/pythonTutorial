# The pass Statement

## Definition
`pass` is a statement that **does nothing**. Python needs some code inside a block, so `pass` is a placeholder where you will add code later.

## Syntax
```python
if condition:
    pass

def function_name():
    pass

class MyClass:
    pass
```

## Flowchart
```mermaid
flowchart TD
    A(["Python reaches pass"]) --> B["Nothing happens"]
    B --> C(["Continue with the next statement"])
```

## Key points
- An empty block without `pass` is a `SyntaxError`.
- `pass` is useful while planning: write the structure first, fill in the details later.
- `...` (an ellipsis) can be used as a placeholder in the same way.
