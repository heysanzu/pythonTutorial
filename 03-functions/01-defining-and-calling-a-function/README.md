# Defining and Calling a Function

## Definition
A **function** is a named block of code that does one job. You write it once with `def` and run it as often as you like by **calling** it.

## Syntax
```python
def function_name(parameters):
    statements

function_name(arguments)
```

## Flowchart
```mermaid
flowchart TD
    A(["Program starts"]) --> B["def: Python stores the function, the body does not run yet"]
    B --> C["Call: greet('Sam')"]
    C --> D["Jump into the function body"]
    D --> E["Run the statements"]
    E --> F["Return to the line after the call"]
    F --> G(["Program continues"])
```

## Example
```python
def greet(name):
    print("Hello,", name)

greet("Sam")
greet("Ana")
```

## Key points
- Define a function before you call it.
- The body must be indented.
- Functions avoid repeating code and give pieces of code a clear name.
