# Trailing Zeros in a Factorial

**Problem:** Count the zeros at the end of n!.

**Idea:** Each zero needs a factor 5, so add n // 5 + n // 25 + n // 125 and so on.

## Example output
```text
5 1
10 2
25 6
100 24
1000 249
```
