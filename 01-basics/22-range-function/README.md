# The range() Function

## Definition
`range()` produces a sequence of whole numbers. It is most often used to repeat something a set number of times in a `for` loop.

## Syntax
```python
range(stop)               # 0 up to stop - 1
range(start, stop)        # start up to stop - 1
range(start, stop, step)  # jump by step
```

## Flowchart
```mermaid
flowchart TD
    A(["range(start, stop, step)"]) --> B["number = start"]
    B --> C{"number is before stop?"}
    C -->|Yes| D["Give number to the loop"]
    D --> E["number = number + step"]
    E --> C
    C -->|No| F(["Sequence ends"])
```

## Example
```python
for i in range(5):          # 0 1 2 3 4
    print(i)
for i in range(2, 10, 3):   # 2 5 8
    print(i)
for i in range(5, 0, -1):   # 5 4 3 2 1
    print(i)
```

## Key points
- The `stop` value is never included.
- A negative step counts down.
- `range` does not build a list, it creates numbers when needed.
