# Lists

## Definition
A **list** is an ordered, changeable (mutable) collection of items written inside square brackets. Items can be of any type and can repeat.

## Syntax
```python
items = [10, "apple", 3.5, True]
empty = []
numbers = list(range(5))
```

## Flowchart
```mermaid
flowchart TD
    A(["Create a list with [ ]"]) --> B["Items are stored in order, each with an index"]
    B --> C{"What do you want to do?"}
    C -->|"Read an item"| D["items[index]"]
    C -->|"Change an item"| E["items[index] = new_value"]
    C -->|"Know the size"| F["len(items)"]
    D --> G(["Use the result"])
    E --> G
    F --> G
```

## Example
```python
colours = ["red", "green", "blue"]
print(colours[0], len(colours))
colours[1] = "yellow"
print(colours)
```

## Key points
- Indexes start at `0`.
- Lists can hold mixed types and other lists.
- Lists are mutable: you can change them after creating them.
