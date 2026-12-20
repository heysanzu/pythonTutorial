# Dictionaries

Key-value pairs: `{"name": "Sam", "age": 21}`. Insertion ordered since Python 3.7.

## Common methods
`get`, `keys`, `values`, `items`, `update`, `pop`, `setdefault`

## Notes
- `d.get(key, default)` avoids `KeyError`.
- Keys must be hashable (str, int, tuple).
- Merge with `a | b` (3.9+).
