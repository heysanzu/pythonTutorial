# Blackjack Hand Value

**Problem:** Compute the best value of a blackjack hand with flexible aces.

**Idea:** Count aces as 11, then reduce to 1 while over 21.

## Example output
```text
['A', 'K'] 21
['A', 'A', '9'] 21
['10', '7', '5'] 22
['5', '4', 'A'] 20
['A', 'A', 'A', 'A'] 14
```
