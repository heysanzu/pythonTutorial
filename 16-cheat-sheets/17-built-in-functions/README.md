# Built-in Functions Cheat Sheet

Functions you can use without importing anything.

## Everyday
| Function | Example | Result |
|----------|---------|--------|
| `print()` | `print("hi")` | shows text |
| `input()` | `input("Age: ")` | reads text |
| `len()` | `len([1, 2, 3])` | `3` |
| `type()` | `type(3.5)` | `float` |
| `range()` | `list(range(3))` | `[0, 1, 2]` |
| `help()` | `help(str.split)` | shows documentation |
| `dir()` | `dir("a")` | lists attributes |

## Numbers
| Function | Example | Result |
|----------|---------|--------|
| `abs()` | `abs(-5)` | `5` |
| `round()` | `round(3.14159, 2)` | `3.14` |
| `pow()` | `pow(2, 5)` | `32` |
| `divmod()` | `divmod(17, 5)` | `(3, 2)` |
| `sum()` | `sum([1, 2, 3])` | `6` |
| `min()`, `max()` | `max(3, 9, 4)` | `9` |

## Conversion
| Function | Example | Result |
|----------|---------|--------|
| `int()` | `int("42")` | `42` |
| `float()` | `float("2.5")` | `2.5` |
| `str()` | `str(7)` | `"7"` |
| `bool()` | `bool([])` | `False` |
| `list()` | `list("abc")` | `["a", "b", "c"]` |
| `tuple()`, `set()`, `dict()` | `set([1, 1, 2])` | `{1, 2}` |
| `bin()`, `hex()`, `oct()` | `bin(10)` | `0b1010` |
| `chr()`, `ord()` | `ord("A")` | `65` |

## Working with sequences
| Function | What it does |
|----------|--------------|
| `sorted(x, key=..., reverse=...)` | new sorted list |
| `reversed(x)` | iterator in reverse |
| `enumerate(x)` | index and item pairs |
| `zip(a, b)` | pair items together |
| `map(f, x)` | apply a function to every item |
| `filter(f, x)` | keep items that pass |
| `any(x)`, `all(x)` | at least one true, every one true |

## Objects
| Function | What it does |
|----------|--------------|
| `isinstance(x, int)` | type check |
| `hasattr(obj, "name")` | does the attribute exist |
| `getattr(obj, "name", default)` | read an attribute |
| `id(x)` | identity of an object |
| `callable(x)` | can it be called |
| `open(path, mode)` | open a file |
