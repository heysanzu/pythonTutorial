# Returning Multiple Values

## Definition
A function can return several values separated by commas. Python packs them into a **tuple**, and the caller can **unpack** them into separate variables.

## Syntax
```python
def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([4, 9, 1])
```

## Flowchart
```mermaid
flowchart TD
    A(["return a, b"]) --> B["Python packs the values into a tuple (a, b)"]
    B --> C["The caller receives the tuple"]
    C --> D{"Unpacked into names?"}
    D -->|"low, high = ..."| E["Each name gets one value"]
    D -->|"result = ..."| F["result holds the whole tuple"]
```

## Key points
- Use `_` for a value you do not need: `_, high = min_max(data)`.
- For many values, return a dictionary or a named tuple so the meaning is clear.
