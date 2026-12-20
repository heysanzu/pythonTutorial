# Exception Handling

Errors at runtime are exceptions. Handle them instead of crashing.

```python
try:
    ...
except SomeError as e:
    ...
else:
    ...      # no error happened
finally:
    ...      # always runs
```

- Catch specific exceptions, never a bare `except:`.
- `raise` triggers an exception.
- Create custom exceptions by subclassing `Exception`.
