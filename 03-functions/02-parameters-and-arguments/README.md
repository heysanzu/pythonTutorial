# Parameters and Arguments

## Definition
**Parameters** are the names in the function definition. **Arguments** are the actual values you pass in the call. Arguments are matched to parameters by position.

## Syntax
```python
def power(base, exponent):      # base and exponent are parameters
    return base ** exponent

power(2, 10)                    # 2 and 10 are arguments
```

## Flowchart
```mermaid
flowchart TD
    A(["power(2, 10)"]) --> B["Argument 2 goes to base"]
    B --> C["Argument 10 goes to exponent"]
    C --> D{"Right number of arguments?"}
    D -->|Yes| E["Run the body"]
    D -->|No| F["TypeError"]
```

## Key points
- Too few or too many arguments cause a `TypeError`.
- Arguments can be any object: numbers, text, lists, even other functions.
- Changing a mutable argument (like a list) inside the function changes the original.
