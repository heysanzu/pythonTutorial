# Power of Two Check

**Problem:** Is a number a power of two (1, 2, 4, 8, ...)?

**Idea:** A power of two has exactly one 1 bit, so `n & (n - 1)` is 0.
