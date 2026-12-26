# Regex Parse Log Lines

**Problem:** Split a log line into its fields.

**Idea:** Named groups make each field easy to read.

## Example output
```text
{'ip': '192.168.1.10', 'time': '24/Dec/2026:10:15:32', 'method': 'GET', 'path': '/index.html', 'status': '200'}
```
