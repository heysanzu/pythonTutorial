# The else Statement

## Definition
`else` gives the **other path** of an `if`. Exactly one of the two blocks runs: the `if` block when the condition is true, otherwise the `else` block.

## Syntax
```python
if condition:
    # when True
else:
    # when False
```

## Flowchart
```mermaid
flowchart TD
    A(["Start"]) --> B{"Is the condition True?"}
    B -->|Yes| C["Run the if block"]
    B -->|No| D["Run the else block"]
    C --> E(["Next statement"])
    D --> E
```

## Example
```python
marks = 62
if marks >= 40:
    print("Pass")
else:
    print("Fail")
```

## Key points
- `else` has no condition of its own.
- It must line up with the `if` it belongs to.
- Only one of the two blocks ever runs.
