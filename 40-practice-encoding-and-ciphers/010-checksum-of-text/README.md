# Checksum of Text

**Problem:** Compute a simple checksum to detect changes.

**Idea:** Add the character codes modulo 256, then compare with CRC32.

## Example output
```text
hello 20 907060870
hellp 21 3138956147
Hello 244 4157704578
```
