# Closures and nonlocal

## Definition
A **closure** is an inner function that remembers the variables of the function that created it, even after that outer function has finished. `nonlocal` lets the inner function **change** such a variable.

## Syntax
```python
def make_counter():
    count = 0
    def step():
        nonlocal count
        count += 1
        return count
    return step
```

## Flowchart
```mermaid
flowchart TD
    A(["counter = make_counter()"]) --> B["count = 0 is created"]
    B --> C["step is returned and remembers count"]
    C --> D["counter() is called"]
    D --> E["nonlocal count: change the outer variable"]
    E --> F["count + 1 is returned"]
    F --> D
```

## Key points
- Each call to `make_counter()` creates a new, separate `count`.
- Closures are how decorators and callbacks keep state.
