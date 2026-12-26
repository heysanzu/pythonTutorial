# Find Largest Files in a Folder

**Problem:** List the biggest files in a directory tree.

**Idea:** Use Path.rglob and stat().st_size.

## Example output
```text
[('b.txt', 500), ('c.txt', 120), ('a.txt', 10)]
```
