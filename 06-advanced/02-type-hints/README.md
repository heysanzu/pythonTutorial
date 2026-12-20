# Type Hints

Annotations describe what types a function expects. Python does not enforce them at runtime, but editors and tools like `mypy` use them to catch bugs.

- `def f(x: int) -> str:`
- `list[int]`, `dict[str, float]`, `tuple[int, ...]`
- `int | None` for optional values (3.10+)
- `TypedDict`, `Protocol`, `Callable` for advanced cases

Check with: `pip install mypy` then `mypy main.py`.
