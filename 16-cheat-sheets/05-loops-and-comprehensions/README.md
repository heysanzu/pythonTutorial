# Loops and Comprehensions Cheat Sheet

Repeat work and build collections in one line.

## Loop helpers
| Tool | Example | Gives |
|------|---------|-------|
| `range(n)` | `range(3)` | 0, 1, 2 |
| `range(a, b, step)` | `range(2, 10, 3)` | 2, 5, 8 |
| `enumerate` | `enumerate(["a", "b"], start=1)` | (1, a), (2, b) |
| `zip` | `zip([1, 2], ["x", "y"])` | (1, x), (2, y) |
| `reversed` | `reversed([1, 2, 3])` | 3, 2, 1 |
| `sorted` | `sorted(words, key=len)` | sorted by length |

```python
for i, name in enumerate(["Ana", "Raj"], start=1):
    print(i, name)

for a, b in zip([1, 2, 3], "abc"):
    print(a, b)

for n in range(10):
    if n == 3:
        continue
    if n == 6:
        break
else:
    print("runs only if there was no break")
```

## Comprehensions
```python
squares = [n * n for n in range(6)]
evens = [n for n in range(10) if n % 2 == 0]
pairs = [(x, y) for x in range(2) for y in range(2)]
lengths = {w: len(w) for w in ["a", "bb", "ccc"]}
unique = {c for c in "mississippi"}
total = sum(n * n for n in range(1000))     # generator, no list in memory
```

## Useful one-liners
| Task | Code |
|------|------|
| Flatten | `[x for row in rows for x in row]` |
| Filter | `list(filter(lambda n: n > 0, nums))` |
| Transform | `list(map(str, nums))` |
| Any or all | `any(n > 9 for n in nums)`, `all(n > 0 for n in nums)` |
| Count matches | `sum(1 for n in nums if n % 2 == 0)` |
