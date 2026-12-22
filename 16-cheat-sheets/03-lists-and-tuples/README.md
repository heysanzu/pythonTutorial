# Lists and Tuples Cheat Sheet

Lists change, tuples do not. Both keep order.

## Create
```python
nums = [3, 1, 2]
empty = []
squares = [n * n for n in range(5)]
point = (4, 7)            # tuple
single = (5,)             # needs the comma
```

## List methods
| Method | What it does |
|--------|--------------|
| `lst.append(x)` | add at the end |
| `lst.extend([x, y])` | add many |
| `lst.insert(i, x)` | add at position i |
| `lst.remove(x)` | delete the first x |
| `lst.pop()` or `lst.pop(i)` | delete and return an item |
| `lst.clear()` | remove everything |
| `lst.index(x)` | position of x |
| `lst.count(x)` | how many x |
| `lst.sort()` | sort in place |
| `lst.reverse()` | reverse in place |
| `lst.copy()` | shallow copy |

## Handy built-ins
| Code | Result for `nums = [3, 1, 2]` |
|------|-------------------------------|
| `len(nums)` | `3` |
| `sum(nums)` | `6` |
| `min(nums)`, `max(nums)` | `1`, `3` |
| `sorted(nums)` | `[1, 2, 3]` (new list) |
| `sorted(nums, reverse=True)` | `[3, 2, 1]` |
| `list(reversed(nums))` | `[2, 1, 3]` |
| `2 in nums` | `True` |

## Slicing
```python
a = [10, 20, 30, 40, 50]
print(a[1:3])      # [20, 30]
print(a[-2:])      # [40, 50]
print(a[::2])      # [10, 30, 50]
print(a[::-1])     # [50, 40, 30, 20, 10]
```

## Unpacking
```python
first, *middle, last = [1, 2, 3, 4, 5]
print(first, middle, last)    # 1 [2, 3, 4] 5
a, b = b, a                   # swap
```

## Copying
`b = a` makes a second name for the same list. Use `a.copy()` or `a[:]` for a shallow copy, and `copy.deepcopy(a)` when the list holds other lists.
