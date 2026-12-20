# Profiling and Optimization

Measure first, then optimize. Guessing wastes time.

- `time.perf_counter()` for quick timing
- `timeit` runs a snippet many times for a reliable average
- `cProfile` shows which functions take the time
- Big wins usually come from a better algorithm or data structure, not clever tricks
- `in` on a set is O(1), on a list it is O(n)
