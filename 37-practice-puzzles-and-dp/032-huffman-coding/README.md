# Huffman Coding

**Problem:** Build prefix codes that give common letters shorter bit strings.

**Idea:** Repeatedly merge the two rarest nodes using a heap.

## Example output
```text
{'a': '0', 'c': '100', 'd': '101', 'b': '110', 'r': '111'}
encoded bits: 23 vs 88
```
