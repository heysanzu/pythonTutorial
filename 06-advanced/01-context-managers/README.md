# Context Managers

The `with` statement guarantees setup and cleanup, even when errors happen.

Two ways to build one:
1. A class with `__enter__` and `__exit__`
2. A generator with `@contextlib.contextmanager`

Typical uses: files, database connections, locks, timers.
