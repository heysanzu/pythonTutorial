# Recursion with Memoization

## Definition
Some recursive functions repeat the same work many times, such as Fibonacci. **Memoization** stores each result the first time it is computed, so later calls just look it up.

## Syntax
```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
```

## Flowchart
```mermaid
flowchart TD
    A(["fib(n)"]) --> B{"Result already stored?"}
    B -->|Yes| C["Return the stored result"]
    B -->|No| D["Compute fib(n-1) + fib(n-2)"]
    D --> E["Store the result"]
    E --> C
```

## Key points
- `fib(35)` without caching makes about 30 million calls, with caching only 36.
- `lru_cache` works for functions whose arguments can be hashed.
- `fib.cache_info()` shows hits and misses.
