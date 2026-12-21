# Pretty Print JSON

**Problem:** Read messy one-line JSON and print it neatly, sorted by key.

**Idea:** `json.loads`, then `json.dumps(indent=..., sort_keys=True)`.
