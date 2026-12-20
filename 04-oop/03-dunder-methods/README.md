# Dunder (Magic) Methods

Special methods with double underscores let your objects behave like built-ins.

| Method | Used by |
|--------|---------|
| `__str__` / `__repr__` | `print`, debugging |
| `__len__` | `len()` |
| `__add__`, `__eq__`, `__lt__` | operators |
| `__getitem__` | indexing |
| `__iter__`, `__next__` | loops |

`dataclasses` generate most of these for simple data classes.
