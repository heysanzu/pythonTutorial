# Big O and Algorithms Cheat Sheet

How the work grows as the input grows. n is the number of items.

## Common growth rates
| Big O | Name | Example |
|-------|------|---------|
| `O(1)` | constant | list index, dictionary lookup |
| `O(log n)` | logarithmic | binary search |
| `O(n)` | linear | loop over a list, `in` on a list |
| `O(n log n)` | linearithmic | `sorted()`, merge sort |
| `O(n^2)` | quadratic | nested loops, bubble sort |
| `O(2^n)` | exponential | naive recursive Fibonacci |

## Python operation costs
| Operation | Cost |
|-----------|------|
| `lst[i]`, `lst.append(x)` | O(1) |
| `lst.insert(0, x)`, `lst.pop(0)` | O(n) |
| `x in lst` | O(n) |
| `x in set` or `x in dict` | O(1) on average |
| `lst.sort()` | O(n log n) |
| `dq.appendleft(x)`, `dq.popleft()` | O(1) |
| `"".join(parts)` | O(n) |
| `s += "x"` in a loop | O(n^2) overall |

## Sorting algorithms
| Algorithm | Best | Average | Worst | Notes |
|-----------|------|---------|-------|-------|
| Bubble | n | n^2 | n^2 | simple, slow |
| Selection | n^2 | n^2 | n^2 | few swaps |
| Insertion | n | n^2 | n^2 | fast on nearly sorted data |
| Merge | n log n | n log n | n log n | stable, needs extra memory |
| Quick | n log n | n log n | n^2 | fast in practice |

## Patterns to remember
- **Two pointers**: walk from both ends of a sorted list.
- **Sliding window**: keep a moving range, add one item, drop one item.
- **Hash map**: trade memory for speed, one pass with a dictionary.
- **Binary search**: halve the range each step on sorted data.
- **Recursion plus memoisation**: cache repeated sub-problems.
- **BFS** uses a queue and finds shortest paths. **DFS** uses a stack or recursion and explores deeply.

```python
def binary_search(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        low, high = (mid + 1, high) if items[mid] < target else (low, mid - 1)
    return -1

print(binary_search([1, 3, 5, 7, 9], 7))
```
