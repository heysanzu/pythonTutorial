# Files and Exceptions Cheat Sheet

Read and write files safely, and handle errors.

## File modes
| Mode | Meaning |
|------|---------|
| `r` | read (default) |
| `w` | write, erases the file first |
| `a` | append to the end |
| `x` | create, fails if it exists |
| `b` | binary, for example `rb` |
| `+` | read and write |

## Read and write
```python
from pathlib import Path

with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("line one\n")

with open("notes.txt", encoding="utf-8") as f:
    for line in f:                 # one line at a time
        print(line.strip())

text = Path("notes.txt").read_text(encoding="utf-8")
Path("copy.txt").write_text(text, encoding="utf-8")
```

## Paths
| Task | Code |
|------|------|
| Join | `Path("data") / "file.csv"` |
| Exists | `p.exists()` |
| Name and extension | `p.name`, `p.suffix` |
| List files | `Path(".").glob("*.py")` |
| Make folder | `p.mkdir(parents=True, exist_ok=True)` |
| Delete file | `p.unlink()` |

## Exceptions
```python
try:
    value = int(text)
    result = 10 / value
except ValueError:
    print("not a number")
except ZeroDivisionError:
    print("cannot divide by zero")
else:
    print("worked:", result)         # no error happened
finally:
    print("always runs")
```

## Raise and define
```python
class InvalidAgeError(Exception):
    pass

def set_age(age):
    if not 0 <= age <= 120:
        raise InvalidAgeError(f"{age} is not valid")
    return age
```

## Common exceptions
| Exception | Cause |
|-----------|-------|
| `ValueError` | right type, wrong value: `int("abc")` |
| `TypeError` | wrong type: `"a" + 1` |
| `KeyError` | missing dictionary key |
| `IndexError` | list index out of range |
| `ZeroDivisionError` | division by zero |
| `FileNotFoundError` | file does not exist |
| `AttributeError` | object has no such attribute |
| `ImportError` | module cannot be imported |
