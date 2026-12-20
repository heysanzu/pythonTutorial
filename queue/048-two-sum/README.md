# Two Sum

**Problem:** Given a list and a target, return the positions of two numbers that add up to the target.

**Idea:** A dictionary remembers numbers already seen. For each number, check if its partner (`target - n`) is there. One pass, O(n).
