# Functions and Scope Interview Questions

### Q1. What is the difference between a function and a method?
A method is a function that belongs to a class or object and receives `self` (or `cls`) as the first argument.

### Q2. What is the LEGB rule?
Name lookup order: Local, Enclosing, Global, Built-in.

### Q3. What are default arguments and what is the common trap?
Defaults are evaluated once, when the function is defined. A mutable default is shared between calls.

```python
def add(item, bucket=[]):
    bucket.append(item)
    return bucket

print(add(1), add(2))
```
Fix: use `None` and create the list inside.

### Q4. What is a lambda?
A small anonymous function limited to one expression: `lambda x: x * 2`.

### Q5. What is a closure?
An inner function that remembers variables from the enclosing function even after that function has finished.

```python
def multiplier(n):
    return lambda x: x * n

double = multiplier(2)
print(double(8))
```

### Q6. `global` vs `nonlocal`?
`global` rebinds a module level name inside a function. `nonlocal` rebinds a name in the nearest enclosing function.

### Q7. Are arguments passed by value or by reference?
By object reference ("pass by assignment"). A function receives a reference to the same object, so mutating a list inside is visible outside, but rebinding the name is not.

### Q8. What are `map`, `filter` and `reduce`?
`map` transforms each item, `filter` keeps items that pass a test, `reduce` (from `functools`) folds a sequence into one value.

### Q9. What is recursion and what is its limit?
A function that calls itself. Python limits depth to about 1000 by default (`sys.getrecursionlimit()`), so deep recursion should be a loop.

### Q10. What is `functools.lru_cache`?
A decorator that caches results by arguments, turning repeated recursive work like Fibonacci into fast lookups.

### Q11. What are keyword-only and positional-only parameters?
```python
def f(a, /, b, *, c):
    return a + b + c

print(f(1, 2, c=3))
```
`a` must be positional, `c` must be passed by keyword.
