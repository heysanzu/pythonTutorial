# Rotate a List

**Problem:** Rotate a list k places to the right: [1,2,3,4,5] rotated by 2 is [4,5,1,2,3].

**Idea:** Slice and join, using `k % len` so large k still works. `deque.rotate` does it in place.
