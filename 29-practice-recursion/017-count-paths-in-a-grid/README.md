# Count Paths in a Grid

**Problem:** Count routes from the top left to the bottom right moving only right or down.

**Idea:** paths(r, c) = paths(r - 1, c) + paths(r, c - 1).

## Example output
```text
(2, 2) 2
(3, 3) 6
(3, 7) 28
(10, 10) 48620
```
