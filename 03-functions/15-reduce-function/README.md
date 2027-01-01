# The reduce() Function

## Definition
`functools.reduce(function, iterable)` **combines all items into one value** by applying a two argument function again and again, carrying the result forward.

## Syntax
```python
from functools import reduce
reduce(lambda a, b: a + b, [1, 2, 3, 4])   # 10
```

## Flowchart
```mermaid
flowchart TD
    A(["reduce(f, [1, 2, 3, 4])"]) --> B["result = f(1, 2) = 3"]
    B --> C["result = f(3, 3) = 6"]
    C --> D["result = f(6, 4) = 10"]
    D --> E(["One final value: 10"])
```

## Key points
- A third argument gives a starting value: `reduce(f, items, 0)`.
- For sums and products, `sum()` and `math.prod()` are clearer.
