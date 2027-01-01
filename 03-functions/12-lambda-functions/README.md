# Lambda Functions

## Definition
A **lambda** is a small anonymous function written in one line. It can take any number of arguments but contains a single expression, which is its result.

## Syntax
```python
square = lambda x: x * x
add = lambda a, b: a + b
```

## Flowchart
```mermaid
flowchart TD
    A(["lambda x: x * x"]) --> B["Creates a function object, no name needed"]
    B --> C["Called with an argument, for example 5"]
    C --> D["Evaluate the expression x * x"]
    D --> E(["The value 25 is returned"])
```

## Key points
- Perfect for short functions passed to `sorted`, `map` and `filter`.
- For anything longer than one expression, write a normal `def`.
