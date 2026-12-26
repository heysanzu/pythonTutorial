# Run Length Encoding of Binary Data

**Problem:** Compress long runs of equal bytes.

**Idea:** Store each byte with a repeat count.

## Example output
```text
[(0, 10), (255, 4), (7, 3), (0, 6)]
23 bytes -> 8 bytes
```
