# The else Clause of a Loop

## Definition
A loop can have an `else` block. It runs **when the loop finishes normally**, that is, when it was **not** stopped by `break`.

## Syntax
```python
for item in sequence:
    if found:
        break
else:
    # runs only if the loop never hit break
    statement
```

## Flowchart
```mermaid
flowchart TD
    A(["Loop starts"]) --> B{"More items?"}
    B -->|Yes| C["Take the next item"]
    C --> D{"Found what we want?"}
    D -->|Yes| E["break"]
    D -->|No| B
    B -->|No| F["else block runs"]
    E --> G(["Code after the loop"])
    F --> G
```

## Example
```python
for n in [3, 5, 7]:
    if n % 2 == 0:
        print("found an even number")
        break
else:
    print("no even number found")
```

## Key points
- Think of it as "no break happened".
- Handy for searches: the `else` reports "not found".
