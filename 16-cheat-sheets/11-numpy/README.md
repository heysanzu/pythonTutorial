# NumPy Cheat Sheet

Fast arrays and maths. Import it as `import numpy as np`.

## Create
| Code | Result |
|------|--------|
| `np.array([1, 2, 3])` | from a list |
| `np.zeros((2, 3))` | 2x3 of zeros |
| `np.ones(4)` | four ones |
| `np.arange(0, 10, 2)` | 0, 2, 4, 6, 8 |
| `np.linspace(0, 1, 5)` | 5 evenly spaced numbers |
| `np.eye(3)` | identity matrix |
| `np.random.default_rng(1).random(3)` | random numbers |

## Shape
| Code | Meaning |
|------|---------|
| `a.shape`, `a.ndim`, `a.size` | dimensions |
| `a.dtype` | element type |
| `a.reshape(2, 3)` | new shape |
| `a.T` | transpose |
| `a.flatten()` | one dimension |
| `np.concatenate([a, b])` | join |

## Maths
```python
import numpy as np

a = np.array([1, 2, 3, 4, 5, 6])
print(a * 2, a + 10, a ** 2)         # works on every item
print(a.sum(), a.mean(), a.std(), a.max())
m = a.reshape(2, 3)
print(m.sum(axis=0))                 # down each column
print(m.sum(axis=1))                 # across each row
print(m @ m.T)                       # matrix product
```

## Select
| Code | Meaning |
|------|---------|
| `a[2]`, `a[-1]` | one item |
| `a[1:4]` | slice |
| `m[1, 2]` | row 1, column 2 |
| `m[:, 0]` | first column |
| `a[a > 3]` | items that pass a test |
| `np.where(a > 3, 1, 0)` | choose by condition |

## Handy functions
`np.sort`, `np.argsort`, `np.unique`, `np.cumsum`, `np.dot`, `np.round`, `np.isnan`, `np.argmax`, `np.percentile`, `np.corrcoef`.

Broadcasting lets a row of shape `(3,)` be added to a matrix of shape `(2, 3)` without a loop.
