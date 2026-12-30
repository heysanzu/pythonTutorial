# match and case

## Definition
`match` compares one value against several **patterns** and runs the block of the first pattern that fits. It is a tidy alternative to a long `elif` chain (Python 3.10 and newer).

## Syntax
```python
match value:
    case pattern1:
        block1
    case pattern2 | pattern3:
        block2
    case _:
        default_block
```

## Flowchart
```mermaid
flowchart TD
    A(["Start with the value"]) --> B{"Matches case 1?"}
    B -->|Yes| C["Run block 1"]
    B -->|No| D{"Matches case 2?"}
    D -->|Yes| E["Run block 2"]
    D -->|No| F["case underscore: default block"]
    C --> G(["Next statement"])
    E --> G
    F --> G
```

## Example
```python
command = "stop"
match command:
    case "start":
        print("Starting")
    case "stop" | "halt":
        print("Stopping")
    case _:
        print("Unknown")
```

## Key points
- `_` matches anything, so it works as the default case.
- Use `|` to match several values in one case.
- Patterns can also unpack lists and add conditions with `if`.
