# Data Types and Structures Interview Questions

### Q1. List the built-in data types.
Numbers (`int`, `float`, `complex`), `bool`, `str`, `list`, `tuple`, `set`, `frozenset`, `dict`, `bytes`, `NoneType`.

### Q2. Difference between list and tuple?
Lists are mutable, tuples are immutable. Tuples are slightly faster, can be dictionary keys and signal "this should not change".

### Q3. When would you use a set?
To remove duplicates, test membership in O(1) average time, and do union, intersection and difference.

### Q4. How does a dictionary work internally?
It is a hash table. The key is hashed to find where its value is stored, so lookups, inserts and deletes are O(1) on average. Keys must be hashable.

### Q5. Are dictionaries ordered?
Yes, they keep insertion order since Python 3.7.

### Q6. Shallow copy vs deep copy?
A shallow copy copies the outer container but shares inner objects. A deep copy copies everything recursively.

```python
import copy
a = [[1, 2], [3]]
shallow = copy.copy(a)
deep = copy.deepcopy(a)
a[0].append(99)
print(shallow[0], deep[0])
```

### Q7. What is a list comprehension and why use it?
A compact way to build a list: `[n * n for n in range(5) if n % 2 == 0]`. It is usually faster and clearer than a manual loop.

### Q8. How do you remove duplicates but keep order?
```python
items = [3, 1, 3, 2, 1]
print(list(dict.fromkeys(items)))
```

### Q9. How do you sort a list of dictionaries by a key?
```python
people = [{"n": "Ana", "age": 30}, {"n": "Raj", "age": 22}]
print(sorted(people, key=lambda p: p["age"]))
```

### Q10. What is the difference between `append` and `extend`?
`append(x)` adds `x` as one element. `extend(iterable)` adds every element of the iterable.

### Q11. What does slicing `[::-1]` do?
It reverses a sequence by using a step of -1.

### Q12. What is the time complexity of common list operations?
Index access O(1), append O(1) amortised, insert or delete at the start O(n), `in` search O(n), sort O(n log n).

### Q13. What is a `defaultdict`?
A dictionary from `collections` that creates a default value for a missing key, such as `defaultdict(list)`.
