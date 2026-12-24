# Derangements

**Problem:** Count permutations where no item stays in its original place.

**Idea:** D(n) = (n - 1) x (D(n - 1) + D(n - 2)).

## Example output
```text
[1, 0, 1, 2, 9, 44, 265, 1854, 14833, 133496, 1334961]
```
