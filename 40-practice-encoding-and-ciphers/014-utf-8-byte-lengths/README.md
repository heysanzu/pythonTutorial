# UTF 8 Byte Lengths

**Problem:** See how many bytes different characters need.

**Idea:** ASCII uses one byte, other characters use two to four.

## Example output
```text
'a' 1 b'a'
'é' 2 b'\xc3\xa9'
'₹' 3 b'\xe2\x82\xb9'
'中' 3 b'\xe4\xb8\xad'
'😀' 4 b'\xf0\x9f\x98\x80'
```
