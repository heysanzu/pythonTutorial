# Removing Items from a List

## Definition
You can remove by **value** with `remove()`, by **position** with `pop()` or `del`, or empty the list with `clear()`.

## Syntax
```python
items.remove(x)      # first x, error if missing
items.pop()          # last item, returns it
items.pop(index)     # item at index, returns it
del items[index]     # delete by position
items.clear()        # remove everything
```

## Flowchart
```mermaid
flowchart TD
    A(["Remove something"]) --> B{"What do you know?"}
    B -->|"The value"| C["remove(value)"]
    B -->|"The position and you want the item"| D["pop(index)"]
    B -->|"The position only"| E["del items[index]"]
    B -->|"Nothing, empty it"| F["clear()"]
    C --> G(["List is shorter"])
    D --> G
    E --> G
    F --> G
```

## Key points
- `remove()` raises `ValueError` when the value is not in the list.
- `pop()` on an empty list raises `IndexError`.
- Do not remove items from a list while looping over it, loop over a copy instead.
