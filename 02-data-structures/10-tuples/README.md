# Tuples

## Definition
A **tuple** is an ordered collection like a list, but it is **immutable**: once created, its items cannot be changed. Tuples are written with round brackets.

## Syntax
```python
point = (4, 7)
single = (5,)          # the comma makes it a tuple
empty = ()
```

## Flowchart
```mermaid
flowchart TD
    A(["Need a collection"]) --> B{"Will the items change?"}
    B -->|Yes| C["Use a list"]
    B -->|No| D["Use a tuple"]
    D --> E["Safer, slightly faster, can be a dictionary key"]
```

## Key points
- Trying `t[0] = 1` raises `TypeError`.
- Tuples are perfect for fixed records such as coordinates or RGB colours.
- Functions that return several values really return a tuple.
