# Higher-Order Functions

## Definition
In Python **functions are values**. A **higher-order function** takes another function as an argument, or returns a function. `map`, `filter` and `sorted(key=...)` are all higher-order functions.

## Syntax
```python
def apply(func, value):
    return func(value)

apply(abs, -5)
```

## Flowchart
```mermaid
flowchart TD
    A(["apply(func, value)"]) --> B["func is just a name pointing to a function"]
    B --> C["Call func(value)"]
    C --> D(["Return what func returned"])
    E(["make_adder(5)"]) --> F["Define add inside"]
    F --> G(["Return the function add"])
```

## Key points
- Store functions in lists and dictionaries to choose behaviour by name.
- Pass a function without brackets: `apply(abs, -5)`. With brackets you would call it first.
