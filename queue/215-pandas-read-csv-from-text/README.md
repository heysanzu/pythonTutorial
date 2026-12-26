# Pandas Read CSV from Text

**Problem:** Load a table from a string as if it were a file.

**Idea:** io.StringIO behaves like an open file.

## Example output
```text
  name  marks   city
0  Ana     88  Patna
1  Raj     72  Delhi
2  Lee     95  Patna
{'Delhi': 72.0, 'Patna': 91.5}
```
