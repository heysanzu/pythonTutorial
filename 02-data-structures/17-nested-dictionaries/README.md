# Nested Dictionaries

## Definition
A **nested dictionary** has dictionaries (or lists) as values. It models structured records, like data read from JSON.

## Syntax
```python
data = {"user": {"name": "Sam", "skills": ["python", "sql"]}}
data["user"]["name"]
data["user"]["skills"][0]
```

## Flowchart
```mermaid
flowchart TD
    A(["data['user']['name']"]) --> B["data['user'] returns the inner dictionary"]
    B --> C["['name'] looks up a key in the inner dictionary"]
    C --> D(["The value"])
```

## Key points
- Use `.get()` at each level when a key may be missing.
- `setdefault` creates an inner dictionary when it does not exist yet.
