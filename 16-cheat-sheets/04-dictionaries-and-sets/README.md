# Dictionaries and Sets Cheat Sheet

Dictionaries map keys to values. Sets keep unique items.

## Dictionary basics
```python
d = {"name": "Sam", "age": 21}
d["city"] = "Patna"          # add or change
print(d["name"])             # Sam
print(d.get("phone", "none"))  # safe lookup with default
del d["age"]
print("name" in d)           # True
```

## Dictionary methods
| Method | What it does |
|--------|--------------|
| `d.keys()` | all keys |
| `d.values()` | all values |
| `d.items()` | key and value pairs |
| `d.get(k, default)` | value or default, no error |
| `d.pop(k)` | remove and return |
| `d.update(other)` | merge another dictionary in |
| `d.setdefault(k, v)` | set only if missing |
| `d.copy()` | shallow copy |

## Loop and build
```python
for key, value in d.items():
    print(key, value)

squares = {n: n * n for n in range(4)}
merged = {**d1, **d2}          # later keys win
counts = {}
for ch in "banana":
    counts[ch] = counts.get(ch, 0) + 1
```

## Sorting a dictionary
```python
marks = {"Ana": 88, "Raj": 72, "Lee": 95}
by_value = dict(sorted(marks.items(), key=lambda kv: kv[1], reverse=True))
```

## Sets
```python
a = {1, 2, 3}
b = {3, 4}
a.add(9)
a.discard(1)
print(a.union(b))              # all items
print(a.intersection(b))       # shared items
print(a.difference(b))         # only in a
print(a.symmetric_difference(b))
print(set([1, 1, 2]))          # removes duplicates
```
- Operators: `a | b` union, `a & b` intersection, `a - b` difference, `a ^ b` symmetric difference.
- An empty set is `set()`, because `{}` is an empty dictionary.
- Membership with `in` is very fast for sets and dictionaries.
