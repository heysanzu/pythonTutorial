# Comments and Indentation

## Definition
A **comment** is text that Python ignores. It explains the code to humans. **Indentation** is the space at the start of a line. In Python it is part of the syntax: it shows which lines belong together in a block.

## Syntax
```python
# a single line comment
x = 5  # a comment after code

"""
A triple quoted string can hold a
longer note. Used first in a function,
it is called a docstring.
"""

if x > 3:
    print("indented lines form a block")
```

## Flowchart
```mermaid
flowchart TD
    A(["Python reads a line"]) --> B{"Does it start with #?"}
    B -->|Yes| C["Ignore the whole line"]
    B -->|No| D{"Is it indented more than the line above?"}
    D -->|Yes| E["It belongs to the block above"]
    D -->|No| F["Run it as a normal statement"]
    C --> G(["Read the next line"])
    E --> G
    F --> G
```

## Key points
- Use 4 spaces for each level of indentation.
- Mixing tabs and spaces causes an `IndentationError`.
- Write comments that explain **why**, not what the code already says.
