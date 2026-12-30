# Variables

## Definition
A **variable** is a name that points to a value stored in memory. You create one by assigning a value with `=`. Python decides the type from the value.

## Syntax
```python
name = value
a = b = 0          # same value to several names
x, y = 1, 2        # several values at once
```

## Flowchart
```mermaid
flowchart TD
    A(["Start"]) --> B["Python evaluates the value on the right"]
    B --> C["The value is stored in memory"]
    C --> D["The name on the left points to it"]
    D --> E{"Assign the name again?"}
    E -->|Yes| F["The name now points to the new value"]
    E -->|No| G["Use the name in later statements"]
    F --> G
    G --> H(["End"])
```

## Naming rules
- Start with a letter or underscore, then letters, digits and underscores.
- No spaces and no Python keywords such as `if` or `for`.
- Names are case sensitive: `age` and `Age` are different.
- Use `snake_case` for variable names.

## Key points
- A variable can be reassigned, even to a different type.
- `del name` removes a variable.
- Swap two variables with `a, b = b, a`.
