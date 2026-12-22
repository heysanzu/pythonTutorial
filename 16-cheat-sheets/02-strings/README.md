# Python Strings Cheat Sheet

Every common string operation, with the result you get.

## Create and combine
| Task | Code | Result |
|------|------|--------|
| Join with `+` | `"py" + "thon"` | `python` |
| Repeat | `"ab" * 3` | `ababab` |
| Length | `len("hello")` | `5` |
| Multi-line | `"""line1` newline `line2"""` | two lines |
| Raw string | `r"C:\new"` | backslashes kept |

## Index and slice
| Code | Result for `s = "python"` |
|------|---------------------------|
| `s[0]` | `p` |
| `s[-1]` | `n` |
| `s[1:4]` | `yth` |
| `s[:2]` | `py` |
| `s[2:]` | `thon` |
| `s[::2]` | `pto` |
| `s[::-1]` | `nohtyp` |

## Methods
| Method | What it does |
|--------|--------------|
| `s.upper()`, `s.lower()`, `s.title()` | change case |
| `s.strip()`, `s.lstrip()`, `s.rstrip()` | remove spaces from the ends |
| `s.split(",")` | text to list |
| `",".join(items)` | list to text |
| `s.replace("a", "b")` | replace all matches |
| `s.find("x")` | index or `-1` |
| `s.count("a")` | number of matches |
| `s.startswith("py")`, `s.endswith("on")` | test the ends |
| `s.isdigit()`, `s.isalpha()`, `s.isalnum()` | test the characters |
| `s.zfill(5)` | pad with zeros |
| `s.center(20, "-")` | centre with a fill character |

## Formatting
```python
name, price = "Pen", 12.5
print(f"{name} costs {price:.2f}")     # Pen costs 12.50
print(f"{1234567:,}")                  # 1,234,567
print(f"{7:03d}")                      # 007
print(f"{0.256:.1%}")                  # 25.6%
print(f"{name:>8}|{name:<8}|{name:^8}")
print("{} is {}".format("sky", "blue"))
```
