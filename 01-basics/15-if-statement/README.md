# The if Statement

## Definition
The `if` statement runs a block of code **only when a condition is true**. If the condition is false, Python skips the block and carries on.

## Syntax
```python
if condition:
    # runs only when condition is True
    statement
```

## Flowchart
```mermaid
flowchart TD
    A(["Start"]) --> B{"Is the condition True?"}
    B -->|Yes| C["Run the indented block"]
    B -->|No| D["Skip the block"]
    C --> E(["Next statement"])
    D --> E
```

## Example
```python
temperature = 34
if temperature > 30:
    print("It is hot today")
print("This line always runs")
```

## Key points
- The line with `if` ends with a colon `:`.
- The block must be indented, 4 spaces is the standard.
- Many values count as false: `0`, `""`, `[]`, `None`, `False`. Everything else counts as true.
