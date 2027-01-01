# Default Arguments

## Definition
A parameter can have a **default value**. If the caller leaves that argument out, Python uses the default.

## Syntax
```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

greet("Sam")             # Hello, Sam!
greet("Sam", "Welcome")  # Welcome, Sam!
```

## Flowchart
```mermaid
flowchart TD
    A(["greet('Sam')"]) --> B{"Was a value given for greeting?"}
    B -->|Yes| C["Use the given value"]
    B -->|No| D["Use the default 'Hello'"]
    C --> E(["Run the body"])
    D --> E
```

## Key points
- Parameters with defaults must come **after** those without.
- Never use a mutable default such as `[]`. It is created once and shared by every call. Use `None` instead.
