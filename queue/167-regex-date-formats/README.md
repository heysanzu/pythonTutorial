# Regex Date Formats

**Problem:** Recognise dates written in different styles.

**Idea:** Alternation lets one pattern accept several formats.

## Example output
```text
2026-12-25    True
25/12/2026    True
25 Dec 2026   True
2026/12/25    False
Dec 25 2026   False
```
