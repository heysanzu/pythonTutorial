# Create List of Lists Correctly

**Problem:** Show why [[0] * 3] * 3 is a trap and how to avoid it.

**Idea:** The multiplication copies references to the same inner list.

## Example output
```text
wrong: [[9, 0, 0], [9, 0, 0], [9, 0, 0]]
right: [[9, 0, 0], [0, 0, 0], [0, 0, 0]]
```
