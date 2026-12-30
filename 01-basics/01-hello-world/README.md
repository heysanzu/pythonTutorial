# Hello World and print()

## Definition
`print()` is a built-in function that shows values on the screen. It is usually the first thing you learn, because it lets you see what your program is doing.

## Syntax
```python
print(value1, value2, sep=" ", end="\n")
```
- `sep` is placed between values (default: one space).
- `end` is printed after the last value (default: a new line).

## Flowchart
```mermaid
flowchart TD
    A(["Start"]) --> B["Python reads print(...)"]
    B --> C["Evaluate every argument"]
    C --> D["Convert each value to text"]
    D --> E["Join the values with sep"]
    E --> F[/"Write the text and end to the screen"/]
    F --> G(["Next statement"])
```

## Example
```python
print("Hello, World!")
print("Python", "is", "fun")
print("2026", "12", "25", sep="-")
print("No new line", end=" | ")
print("same line")
```

## Key points
- Text must be inside quotes, either `"double"` or `'single'`.
- `print()` with no arguments prints an empty line.
- Numbers can be printed without quotes: `print(42)`.
