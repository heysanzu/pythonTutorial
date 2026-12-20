# Scope, Closures and Recursion

## LEGB rule
Python looks up names in: **L**ocal, **E**nclosing, **G**lobal, **B**uilt-in.

- `global` and `nonlocal` rebind outer names; use them sparingly.
- A **closure** is an inner function that remembers outer variables.

## Recursion
A function calling itself. It needs a base case and progress towards it.
Use `functools.lru_cache` to speed up repeated work.
