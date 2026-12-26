# LCM of a List of Numbers

**Problem:** Find the smallest number divisible by every number in a list.

**Idea:** Combine pairwise with `lcm(a, b) = a * b / gcd(a, b)` using `reduce`.
