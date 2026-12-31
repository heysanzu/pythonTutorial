# Copying a List

## Definition
`b = a` does **not** copy a list, it gives the same list a second name. To get a real copy use `a.copy()`, `a[:]` or `list(a)`. A **deep copy** (`copy.deepcopy`) also copies lists nested inside.

## Syntax
```python
b = a            # same list, two names
b = a.copy()     # shallow copy
b = a[:]         # shallow copy
import copy
b = copy.deepcopy(a)
```

## Flowchart
```mermaid
flowchart TD
    A(["Need a second list"]) --> B{"Does it hold other lists?"}
    B -->|No| C["a.copy() or a[:]"]
    B -->|Yes| D["copy.deepcopy(a)"]
    C --> E(["Changing one list does not change the other"])
    D --> E
```

## Key points
- A shallow copy shares the inner lists with the original.
- Use `is` to test whether two names point to the same list.
