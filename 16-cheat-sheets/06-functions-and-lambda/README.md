# Functions and Lambda Cheat Sheet

Define, call and combine functions.

## Define
```python
def greet(name, greeting="Hello"):
    """Return a greeting."""
    return f"{greeting}, {name}!"

greet("Sam")
greet("Sam", greeting="Hi")
```

## Parameters
| Kind | Example | Notes |
|------|---------|-------|
| Positional | `def f(a, b)` | order matters |
| Default | `def f(a, b=2)` | defaults come last |
| `*args` | `def f(*args)` | extra positional values in a tuple |
| `**kwargs` | `def f(**kwargs)` | extra keyword values in a dict |
| Keyword only | `def f(a, *, b)` | `b` must be named |
| Unpack a call | `f(*list, **dict)` | spread values into arguments |

## Return values
```python
def stats(nums):
    return min(nums), max(nums), sum(nums) / len(nums)

low, high, mean = stats([4, 8, 6])
```

## Lambda, map, filter, sorted
```python
square = lambda x: x * x
print(list(map(square, [1, 2, 3])))
print(list(filter(lambda n: n % 2, range(8))))
people = [("Ana", 30), ("Raj", 22)]
print(sorted(people, key=lambda p: p[1]))
```

## Scope and closures
- Python looks for names in this order: Local, Enclosing, Global, Built-in (LEGB).
- `global x` changes a module level name, `nonlocal x` changes an outer function's name.
- A closure remembers the variables of the function that created it.

```python
def counter():
    count = 0
    def step():
        nonlocal count
        count += 1
        return count
    return step
```

## Tips
- Never use a list or dict as a default value, use `None` and create it inside.
- Write a docstring for every public function.
- Use `functools.lru_cache` to remember results of slow recursive functions.
