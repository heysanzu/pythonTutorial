# Standard Library Cheat Sheet

The most useful modules that come with Python.

## math and random
| Code | Meaning |
|------|---------|
| `math.sqrt(x)`, `math.pi` | square root, pi |
| `math.floor(x)`, `math.ceil(x)` | round down, round up |
| `math.gcd(a, b)`, `math.factorial(n)` | gcd, factorial |
| `random.randint(1, 6)` | integer from 1 to 6 |
| `random.choice(items)` | one random item |
| `random.sample(items, k)` | k different items |
| `random.shuffle(items)` | shuffle in place |
| `random.seed(42)` | make results repeatable |

## datetime
```python
from datetime import datetime, timedelta

now = datetime.now()
print(now.strftime("%d %B %Y, %H:%M"))
when = datetime.strptime("2026-12-25", "%Y-%m-%d")
print(when + timedelta(days=7))
```
Common codes: `%Y` year, `%m` month, `%d` day, `%H` hour, `%M` minute, `%S` second, `%B` month name, `%A` weekday name.

## collections and itertools
```python
from collections import Counter, defaultdict, deque, namedtuple
from itertools import permutations, combinations, product, chain, accumulate

Counter("banana").most_common(2)      # [('a', 3), ('n', 2)]
groups = defaultdict(list)
queue = deque([1, 2, 3])
list(combinations("abc", 2))
```

## os, sys, pathlib
| Code | Meaning |
|------|---------|
| `os.getcwd()` | current folder |
| `os.environ.get("HOME")` | environment variable |
| `sys.argv` | command line arguments |
| `sys.exit(1)` | stop the program |

## json
```python
import json
text = json.dumps({"a": 1}, indent=2)
data = json.loads(text)
```

## Other helpful modules
- `time`: `time.perf_counter()` to measure, `time.sleep(1)` to wait
- `argparse`: build command line tools
- `logging`: levels, formats and log files
- `sqlite3`: a database in a single file
- `csv`: read and write tables
- `functools`: `lru_cache`, `partial`, `reduce`
- `dataclasses`, `enum`, `typing`, `unittest`
