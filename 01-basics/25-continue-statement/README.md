# The continue Statement

## Definition
`continue` **skips the rest of the current round** and jumps straight to the next one. The loop itself keeps going.

## Syntax
```python
for item in sequence:
    if skip_condition:
        continue
    statement   # skipped when continue ran
```

## Flowchart
```mermaid
flowchart TD
    A(["Loop starts"]) --> B{"More items?"}
    B -->|No| F(["Loop ends"])
    B -->|Yes| C["Take the next item"]
    C --> D{"Is the skip condition True?"}
    D -->|Yes| E["continue: go to the next item"]
    D -->|No| G["Run the rest of the body"]
    E --> B
    G --> B
```

## Example
```python
for n in range(1, 8):
    if n % 2 == 0:
        continue
    print(n)    # only odd numbers
```

## Key points
- Compare: `break` leaves the loop, `continue` only skips one round.
- In a `while` loop make sure the counter is changed before `continue`, or it may loop forever.
