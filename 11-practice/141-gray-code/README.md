# Gray Code

**Problem:** Generate n-bit Gray codes, where neighbouring values differ by one bit.

**Idea:** `i ^ (i >> 1)` converts a number to its Gray code.
