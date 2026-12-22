# Regular Expressions Cheat Sheet

Patterns for searching and validating text. Always write them as raw strings: `r"\d+"`.

## Characters
- `.` any character except a newline
- `\d` a digit, `\D` anything but a digit
- `\w` a letter, digit or underscore, `\W` the opposite
- `\s` whitespace, `\S` the opposite
- `[abc]` one of a, b or c
- `[a-z]` a range, `[^0-9]` anything but a digit

## Counts
- `*` zero or more
- `+` one or more
- `?` zero or one
- `{3}` exactly three, `{2,5}` two to five
- add `?` after a count to make it lazy: `.*?`

## Positions and groups
- `^` start of the text, `$` end of the text
- `\b` word boundary
- `( )` capture group, `(?: )` group without capturing
- `a|b` a or b

## Functions
| Function | Use |
|----------|-----|
| `re.search(p, s)` | first match anywhere |
| `re.match(p, s)` | match at the start |
| `re.fullmatch(p, s)` | the whole text must match |
| `re.findall(p, s)` | list of all matches |
| `re.finditer(p, s)` | iterator of match objects |
| `re.sub(p, repl, s)` | replace matches |
| `re.split(p, s)` | split on a pattern |
| `re.compile(p)` | reuse a pattern |

```python
import re

text = "Call 6299268018 or mail user@example.com"
print(re.findall(r"\d{10}", text))
print(re.search(r"[\w.]+@[\w.]+\.\w+", text).group())
print(re.sub(r"\d", "#", "Order 123"))
m = re.match(r"(\d{4})-(\d{2})-(\d{2})", "2026-12-25")
print(m.groups())
```

## Ready made patterns
| Task | Pattern |
|------|---------|
| Integer | `-?\d+` |
| Decimal | `-?\d+\.\d+` |
| Username | `[a-z][a-z0-9_]{2,15}` |
| Date `2026-12-25` | `\d{4}-\d{2}-\d{2}` |
| Hex colour | `#[0-9a-fA-F]{6}` |
