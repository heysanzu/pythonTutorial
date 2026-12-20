# Comprehensions

A short, readable way to build collections.

```python
[expr for item in iterable if condition]
{k: v for ...}
{x for ...}
(x for ...)   # generator expression
```

Keep them simple; if it needs more than one condition and a nested loop, use a normal loop.
