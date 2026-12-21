# Exceptions and File Handling Interview Questions

### Q1. How does `try / except / else / finally` work?
`try` holds risky code. `except` handles errors. `else` runs if no error happened. `finally` always runs, even after `return`.

### Q2. Why not use a bare `except:`?
It also catches `KeyboardInterrupt` and `SystemExit` and hides bugs. Catch specific exceptions.

### Q3. How do you create a custom exception?
```python
class InvalidAgeError(Exception):
    pass

raise InvalidAgeError("age must be 0-120")
```

### Q4. What is the difference between `raise` and `assert`?
`raise` triggers an exception you choose. `assert` checks a condition during development and can be disabled with `python -O`, so do not use it for input validation.

### Q5. What is exception chaining?
`raise NewError(...) from original` keeps the original error as the cause.

### Q6. Why use `with open(...)`?
It guarantees the file is closed even if an error occurs.

### Q7. What are the file modes?
`r` read, `w` write (truncates), `a` append, `x` create (fails if exists), `b` binary, `+` read and write.

### Q8. How do you read a large file safely?
Iterate over the file object line by line instead of calling `read()`.

```python
with open("big.log", encoding="utf-8") as f:
    for line in f:
        pass
```

### Q9. `read()`, `readline()`, `readlines()`?
`read()` returns the whole content. `readline()` returns one line. `readlines()` returns a list of all lines.

### Q10. What is `pathlib` and why prefer it to `os.path`?
An object oriented path API: `Path("a") / "b.txt"`, `.exists()`, `.read_text()`. It is more readable and portable.

### Q11. How do you work with JSON?
`json.loads` and `json.dumps` for strings, `json.load` and `json.dump` for files.

### Q12. What is `FileNotFoundError` and how do you handle it?
Raised when the path does not exist. Catch it, or check `Path.exists()` first.
