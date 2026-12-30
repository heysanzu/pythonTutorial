# The while Loop

## Definition
A `while` loop **repeats a block as long as a condition stays true**. The condition is checked before every round, so the loop may run zero times.

## Syntax
```python
while condition:
    # runs while condition is True
    statement
    # change something so the loop can end
```

## Flowchart
```mermaid
flowchart TD
    A(["Start"]) --> B{"Is the condition True?"}
    B -->|Yes| C["Run the loop body"]
    C --> D["Update the variable"]
    D --> B
    B -->|No| E(["Loop finished, continue below"])
```

## Example
```python
count = 3
while count > 0:
    print(count)
    count -= 1
print("Liftoff")
```

## Key points
- Always change something inside the loop, otherwise it never ends (an infinite loop).
- `while True:` with a `break` is a common pattern for "repeat until the user quits".
- Use `for` when the number of rounds is known in advance.
