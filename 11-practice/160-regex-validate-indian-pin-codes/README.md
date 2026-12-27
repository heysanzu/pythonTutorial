# Regex Validate Indian PIN Codes

**Problem:** Check that a PIN code has six digits and does not start with zero.

**Idea:** The pattern is [1-9]\d{5}.

## Example output
```text
800001 True
012345 False
80001 False
8000011 False
ab1234 False
```
