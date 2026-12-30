# Type Casting

## Definition
**Type casting** means converting a value from one type to another with a function such as `int()`, `float()`, `str()` or `bool()`.

## Syntax
```python
int("25")      # 25
float("3.5")   # 3.5
str(100)       # "100"
bool(0)        # False
```

## Flowchart
```mermaid
flowchart TD
    A(["Text typed by the user: 25"]) --> B["Call int(text)"]
    B --> C{"Does the text look like a whole number?"}
    C -->|Yes| D["A number is returned"]
    C -->|No| E["ValueError is raised"]
    D --> F(["Use it in maths"])
    E --> G(["Catch it with try and except"])
```

## Key points
- `input()` always returns text, so convert it before doing maths.
- `int(3.9)` cuts the decimals and gives `3`, it does not round.
- Empty values (`0`, `""`, `[]`, `None`) become `False`, everything else `True`.
