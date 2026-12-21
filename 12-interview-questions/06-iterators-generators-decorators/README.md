# Iterators, Generators and Decorators Interview Questions

### Q1. What is an iterable and an iterator?
An iterable can produce an iterator (`__iter__`). An iterator has `__next__` and raises `StopIteration` when finished. Lists are iterable, not iterators.

### Q2. What is a generator?
A function with `yield`. It returns values one at a time and remembers its state, so it uses almost no memory.

```python
def squares(n):
    for i in range(n):
        yield i * i

print(list(squares(5)))
```

### Q3. Generator expression vs list comprehension?
`(x for x in data)` is lazy and uses constant memory. `[x for x in data]` builds the whole list at once.

### Q4. What does `yield from` do?
Delegates to another iterable or generator, yielding each of its values.

### Q5. What is a decorator?
A function that takes a function and returns a new function that wraps it, adding behaviour without changing the original code.

### Q6. Why use `functools.wraps`?
It copies the original function's name and docstring onto the wrapper so introspection and debugging still work.

### Q7. Write a timing decorator.
```python
import time
from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__}: {time.perf_counter() - start:.4f}s")
        return result
    return wrapper
```

### Q8. How do decorators with arguments work?
Add one more level: a function that takes the arguments and returns the actual decorator.

### Q9. What is a context manager?
An object used with `with` that defines `__enter__` and `__exit__`, or a generator decorated with `@contextmanager`, to guarantee setup and cleanup.

### Q10. Can a generator be reused?
No. Once exhausted it yields nothing; create a new one.

### Q11. What are `send()` and `close()` on generators?
`send(value)` pushes a value into a paused generator. `close()` stops it by raising `GeneratorExit` inside.
