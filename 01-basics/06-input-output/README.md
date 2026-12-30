# Input and Output

## Definition
**Output** is what a program shows (with `print()`). **Input** is what a program receives from the user (with `input()`). `input()` always returns text.

## Syntax
```python
name = input("Your name: ")
age = int(input("Your age: "))
print(f"Hello {name}, next year you will be {age + 1}")
```

## Flowchart
```mermaid
flowchart TD
    A(["Start"]) --> B[/"Show the prompt"/]
    B --> C["Wait for the user to type and press Enter"]
    C --> D["input() returns the text"]
    D --> E["Convert it if you need a number"]
    E --> F["Calculate or process"]
    F --> G[/"print() the result"/]
    G --> H(["End"])
```

## Formatting output
- f-strings: `f"{name} is {age}"`
- Decimals: `f"{price:.2f}"` shows two places.
- Width: `f"{n:05d}"` pads with zeros.

## Key points
- Always convert numeric input with `int()` or `float()`.
- Check `input()` results before using them, users make mistakes.
