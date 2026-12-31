# Adding Items to a List

## Definition
Lists grow with three methods: `append()` adds one item at the end, `insert()` adds one item at a position, and `extend()` adds every item of another sequence.

## Syntax
```python
items.append(x)
items.insert(index, x)
items.extend([x, y, z])
items += [x, y]
```

## Flowchart
```mermaid
flowchart TD
    A(["Add something to a list"]) --> B{"How many items?"}
    B -->|"One, at the end"| C["append(x)"]
    B -->|"One, at a position"| D["insert(index, x)"]
    B -->|"Many"| E["extend(other_list)"]
    C --> F(["The list is changed in place"])
    D --> F
    E --> F
```

## Key points
- `append([1, 2])` adds the list as **one** item, `extend([1, 2])` adds two items.
- `insert(0, x)` puts an item at the front (slower for big lists).
- These methods return `None`, they change the list itself.
