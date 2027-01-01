# *args: Any Number of Positional Arguments

## Definition
Writing `*args` in the parameters lets a function accept **any number of positional arguments**. Python collects them in a tuple called `args`.

## Syntax
```python
def total(*args):
    return sum(args)

total(1, 2, 3, 4)
```

## Flowchart
```mermaid
flowchart TD
    A(["total(1, 2, 3, 4)"]) --> B["All positional arguments are collected"]
    B --> C["args = (1, 2, 3, 4)"]
    C --> D["The body can loop over args"]
    D --> E(["Return the result"])
```

## Key points
- The name `args` is a convention, the star is what matters.
- Use `*list` in a call to spread a list into arguments: `total(*[1, 2, 3])`.
