# Docstrings

## Definition
A **docstring** is a string placed first inside a function (or class or module) that **documents** it. Tools and the built-in `help()` read it.

## Syntax
```python
def area(width, height):
    """Return the area of a rectangle."""
    return width * height

help(area)
print(area.__doc__)
```

## Flowchart
```mermaid
flowchart TD
    A(["def area(...)"]) --> B{"First statement is a string?"}
    B -->|Yes| C["Python stores it as __doc__"]
    B -->|No| D["__doc__ is None"]
    C --> E["help(area) and editors show it"]
```

## Key points
- Use triple quotes so the text can span several lines.
- First line: a short summary. Then describe the parameters and the result.
- A comment is for people reading the code, a docstring is for people using the function.
