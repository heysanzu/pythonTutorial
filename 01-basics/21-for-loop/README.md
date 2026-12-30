# The for Loop

## Definition
A `for` loop **repeats a block once for every item** of a sequence (a list, a string, a range and more).

## Syntax
```python
for item in sequence:
    # runs once per item
    statement
```

## Flowchart
```mermaid
flowchart TD
    A(["Start"]) --> B{"Any items left in the sequence?"}
    B -->|Yes| C["Take the next item into the variable"]
    C --> D["Run the loop body"]
    D --> B
    B -->|No| E(["Loop finished, continue below"])
```

## Example
```python
for fruit in ["apple", "banana", "mango"]:
    print(fruit)
```

## Key points
- The loop variable takes each value in turn.
- Strings are sequences of characters: `for ch in "hi"`.
- Use `for` when you know what to loop over, `while` when you loop until something changes.
