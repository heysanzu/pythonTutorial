# String Methods

## Definition
A **method** is a function that belongs to a value. String methods do not change the original string, they return a new one.

| Method | What it does | Example |
|--------|--------------|---------|
| `upper()`, `lower()` | change case | `"Hi".upper()` gives `HI` |
| `strip()` | remove spaces at both ends | `"  a ".strip()` gives `a` |
| `split(sep)` | text to list | `"a,b".split(",")` gives `['a', 'b']` |
| `join(list)` | list to text | `"-".join(["a", "b"])` gives `a-b` |
| `replace(old, new)` | replace text | `"cat".replace("c", "b")` gives `bat` |
| `find(x)` | position or `-1` | `"hello".find("l")` gives `2` |
| `startswith(x)` | test the start | `"python".startswith("py")` |
| `isdigit()` | only digits? | `"123".isdigit()` |

## Flowchart
```mermaid
flowchart TD
    A(["text = '  Hello World  '"]) --> B["text.strip()"]
    B --> C["'Hello World'"]
    C --> D["split()"]
    D --> E["['Hello', 'World']"]
    E --> F["join with '-'"]
    F --> G(["'Hello-World'"])
```

## Key points
- Methods can be chained: `text.strip().lower().split()`.
- The original string never changes, store the result in a variable.
