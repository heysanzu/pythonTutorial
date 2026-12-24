# Chunk a List by Condition

**Problem:** Split a list into runs where a condition stays true.

**Idea:** itertools.groupby with a key function.

## Example output
```text
[(False, [1, 3, 5]), (True, [2, 4]), (False, [7, 9]), (True, [6])]
```
