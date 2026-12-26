# Regex Password Strength Rules

**Problem:** Check password rules with lookaheads.

**Idea:** A lookahead tests a condition without using up characters.

## Example output
```text
abc           False
Password1     False
Str0ng!Pass   True
NOLOWER1!     False
alllower1!    False
```
