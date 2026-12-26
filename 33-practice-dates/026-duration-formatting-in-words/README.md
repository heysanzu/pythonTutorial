# Duration Formatting in Words

**Problem:** Turn seconds into text like 2 days 3 hours 4 minutes.

**Idea:** Peel off each unit and skip zero parts.

## Example output
```text
0 -> 0 seconds
59 -> 59 seconds
3600 -> 1 hour
93784 -> 1 day, 2 hours, 3 minutes, 4 seconds
1000000 -> 11 days, 13 hours, 46 minutes, 40 seconds
```
