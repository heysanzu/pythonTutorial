# Data Types

## Definition
A **data type** tells Python what kind of value something is and what you can do with it. You can check any value with `type()`.

## Built-in basic types
| Type | Example | Meaning |
|------|---------|---------|
| `int` | `42` | whole numbers of any size |
| `float` | `3.14` | numbers with a decimal point |
| `complex` | `2 + 3j` | real and imaginary parts |
| `str` | `"hello"` | text |
| `bool` | `True` | yes or no |
| `NoneType` | `None` | no value |

## Flowchart
```mermaid
flowchart TD
    A(["A value"]) --> B{"What does it look like?"}
    B -->|"Whole number"| C["int"]
    B -->|"Has a decimal point"| D["float"]
    B -->|"Inside quotes"| E["str"]
    B -->|"True or False"| F["bool"]
    B -->|"None"| G["NoneType"]
```

## Key points
- Python figures out the type itself (dynamic typing).
- `int / int` gives a `float`.
- `bool` is a kind of `int`: `True + True` is `2`.
