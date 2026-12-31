# Dictionary Comprehension

## Definition
A **dictionary comprehension** builds a dictionary in one expression: `{key: value for item in sequence}`. Add `if` to filter.

## Syntax
```python
{k: v for k, v in pairs}
{n: n * n for n in range(5)}
{k: v for k, v in d.items() if v > 10}
```

## Flowchart
```mermaid
flowchart TD
    A(["Start with an empty dictionary"]) --> B{"More items?"}
    B -->|No| F(["Return the dictionary"])
    B -->|Yes| C["Take the next item"]
    C --> D{"Passes the if condition?"}
    D -->|No| B
    D -->|Yes| E["Add key: value"]
    E --> B
```

## Key points
- Swap keys and values with `{v: k for k, v in d.items()}`.
- If two items give the same key, the later one wins.
