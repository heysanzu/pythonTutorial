# Keyword Arguments

## Definition
In a call you can name each argument: `name=value`. These are **keyword arguments**. They can be given in any order and make calls easier to read.

## Syntax
```python
def book(city, nights=1, breakfast=False):
    ...

book("Goa", nights=3, breakfast=True)
book(nights=2, city="Delhi")
```

## Flowchart
```mermaid
flowchart TD
    A(["book('Goa', breakfast=True)"]) --> B["Positional arguments fill the first parameters"]
    B --> C["Keyword arguments fill their named parameters"]
    C --> D{"Parameters still without a value?"}
    D -->|"Has a default"| E["Use the default"]
    D -->|"No default"| F["TypeError"]
    D -->|"None missing"| G(["Run the body"])
    E --> G
```

## Key points
- Positional arguments must come before keyword arguments.
- Writing `*` in the definition forces everything after it to be keyword-only.
