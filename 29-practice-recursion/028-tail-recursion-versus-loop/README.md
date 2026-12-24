# Tail Recursion Versus Loop

**Problem:** Compare a recursive sum with a loop and see the recursion limit.

**Idea:** Python does not optimise tail calls, so deep recursion fails.

## Example output
```text
limit: 1000
125250 125250
recursion too deep, but the loop gives 5000050000
```
