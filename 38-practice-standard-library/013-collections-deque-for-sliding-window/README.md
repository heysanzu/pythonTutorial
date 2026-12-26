# collections deque for Sliding Window

**Problem:** Keep only the last n items automatically.

**Idea:** A deque with maxlen drops old items.

## Example output
```text
1 [1] 1.0
2 [1, 2] 1.5
3 [1, 2, 3] 2.0
4 [2, 3, 4] 3.0
5 [3, 4, 5] 4.0
6 [4, 5, 6] 5.0
7 [5, 6, 7] 6.0
```
