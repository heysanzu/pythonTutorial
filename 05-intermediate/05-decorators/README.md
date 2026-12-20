# Decorators

A decorator wraps a function to add behaviour without editing it.

```python
@decorator
def func(): ...
# same as: func = decorator(func)
```

- Use `functools.wraps` to keep the original name and docstring.
- Decorators with arguments need one more level of nesting.
- Common uses: timing, logging, caching, access control.
