# Memory, GIL and Performance Interview Questions

### Q1. How does Python manage memory?
A private heap managed by the interpreter. Objects are freed by **reference counting**, and a **cyclic garbage collector** cleans reference cycles.

### Q2. What is the GIL?
The Global Interpreter Lock lets only one thread run Python bytecode at a time in CPython. It simplifies memory management but stops CPU-bound threads from running in parallel.

### Q3. How do you get real parallelism despite the GIL?
Use `multiprocessing` or `ProcessPoolExecutor` for CPU work, or native extensions like NumPy that release the GIL. Threads and `asyncio` are fine for I/O-bound work.

### Q4. Threading vs multiprocessing vs asyncio?
Threads: simple concurrency for I/O. Processes: parallel CPU work, more memory. Asyncio: thousands of I/O tasks in one thread with `async`/`await`.

### Q5. What is `__slots__`?
A class attribute that fixes the allowed attributes and removes the per-instance `__dict__`, saving memory for many small objects.

### Q6. Why is `x in some_list` slow for big data?
It scans the list, O(n). A set or dict does it in O(1) on average.

### Q7. How do you profile Python code?
`time.perf_counter()` for quick checks, `timeit` for micro benchmarks and `cProfile` to find slow functions.

### Q8. What is string interning and why does `a is b` sometimes work for small ints?
CPython caches small integers (-5 to 256) and some strings, so identical values can share one object. Never rely on this, use `==`.

### Q9. How can you reduce memory use for large data?
Generators, `array` or NumPy arrays, reading files in chunks, pandas `dtype` choices, `__slots__`.

### Q10. What is the difference between `copy` and `deepcopy`?
See the data structures questions: shallow copies share inner objects, deep copies do not.

### Q11. What makes string concatenation in a loop slow?
Strings are immutable, so each `+=` can create a new string. Collect parts in a list and use `"".join(parts)`.
