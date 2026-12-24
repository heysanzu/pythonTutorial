# Nested Dictionary Update

**Problem:** Update a value deep inside a nested dictionary.

**Idea:** Walk down the keys, then assign.

## Example output
```text
{'server': {'port': 8000, 'debug': True}, 'db': {'name': 'app'}, 'cache': {'ttl': 60}}
```
