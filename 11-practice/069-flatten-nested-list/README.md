# Flatten a Nested List

**Problem:** Turn `[1, [2, [3, 4]], 5]` into `[1, 2, 3, 4, 5]`.

**Idea:** Recursion with a generator: yield plain items, recurse into lists.
