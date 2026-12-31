# Nested Lists

## Definition
A **nested list** is a list that contains other lists. It is the usual way to store a table (rows and columns) or a grid.

## Syntax
```python
grid = [[1, 2, 3],
        [4, 5, 6]]
grid[1][2]      # row 1, column 2 -> 6
```

## Flowchart
```mermaid
flowchart TD
    A(["grid[row][col]"]) --> B["grid[row] picks one inner list"]
    B --> C["[col] picks one item of that inner list"]
    C --> D(["The value"])
```

## Key points
- Loop with two `for` loops: one for rows, one for columns.
- Never create a grid with `[[0] * 3] * 3`, all rows would be the same list. Use `[[0] * 3 for _ in range(3)]`.
