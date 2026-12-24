# Flatten a Nested Dictionary

**Problem:** Turn nested keys into one level with dotted names.

**Idea:** Recurse and join the key path.

## Example output
```text
{'user.name': 'Sam', 'user.address.city': 'Patna', 'user.address.pin': '800001', 'active': True}
```
